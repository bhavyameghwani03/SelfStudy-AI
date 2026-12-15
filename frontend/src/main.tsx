import { useState, type FormEvent } from "react";
import { createRoot } from "react-dom/client";
import "./styles.css";

type Profile = {
  name: string;
  institution: string;
  degree: string;
  goals: string;
};

type ProfileView = Profile & { career_paths: string[] };
type Evidence = {
  source_id: string;
  skill_slug: string;
  source_title: string;
  excerpt: string;
  category: string;
  observed_at: string;
  source_type: "fixture" | "github";
  source_url: string | null;
};
type Skill = { slug: string; name: string; evidence: Evidence[] };
type Candidate = Evidence & { skill_name: string };
type Gap = {
  role: string;
  skill: string;
  rationale: string;
  requirement_source: string;
  requirement_version: string;
  status: "assessment_needed" | "evidence_needed";
  evidence: Evidence[];
};

async function api<T>(token: string, path: string, payload?: object, method = payload ? "PUT" : "GET"): Promise<T> {
  const response = await fetch("/api/v1" + path, {
    method,
    headers: {
      Authorization: "Bearer " + token,
      ...(payload ? { "Content-Type": "application/json" } : {}),
    },
    body: payload ? JSON.stringify(payload) : undefined,
  });
  if (!response.ok) {
    if (response.status === 401) throw new Error("Check your owner token and try again.");
    const body = await response.json().catch(() => null);
    if (typeof body?.detail === "string") throw new Error(body.detail);
    throw new Error("The request failed (" + response.status + "). Try again.");
  }
  return response.json();
}

function Source({ evidence }: { evidence: Evidence }) {
  return (
    <div className="source">
      <strong>{evidence.source_url
        ? <a href={evidence.source_url}>{evidence.source_title}</a>
        : evidence.source_title}</strong>
      <p>{evidence.excerpt}</p>
      <small>{evidence.source_type === "fixture" ? "Fixture" : "GitHub"} · {evidence.category} evidence · {evidence.observed_at.slice(0, 10)}</small>
    </div>
  );
}

function App() {
  const [token, setToken] = useState("");
  const [profile, setProfile] = useState<ProfileView | null>(null);
  const [pending, setPending] = useState<Candidate[]>([]);
  const [skills, setSkills] = useState<Skill[]>([]);
  const [repository, setRepository] = useState<string | null>(null);
  const [gaps, setGaps] = useState<Gap[]>([]);
  const [busy, setBusy] = useState(false);
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  async function perform(action: () => Promise<void>) {
    setBusy(true);
    setMessage("");
    setError("");
    try {
      await action();
    } catch (failure) {
      setError(failure instanceof Error ? failure.message : "Something went wrong.");
    } finally {
      setBusy(false);
    }
  }

  async function load(event: FormEvent) {
    event.preventDefault();
    await perform(async () => {
      const [savedProfile, queue, accepted, github, roleGaps] = await Promise.all([
        api<ProfileView>(token, "/profile"),
        api<Candidate[]>(token, "/evidence/pending"),
        api<Skill[]>(token, "/skills"),
        api<{ repository: string | null }>(token, "/github"),
        api<Gap[]>(token, "/gaps"),
      ]);
      setProfile(savedProfile);
      setPending(queue);
      setSkills(accepted);
      setRepository(github.repository);
      setGaps(roleGaps);
    });
  }

  async function save(event: FormEvent) {
    event.preventDefault();
    if (!profile) return;
    const { name, institution, degree, goals } = profile;
    await perform(async () => {
      setProfile(await api<ProfileView>(token, "/profile", { name, institution, degree, goals }));
      setMessage("Profile saved.");
    });
  }

  async function review(sourceId: string, decision: "accepted" | "rejected") {
    await perform(async () => {
      await api<Evidence>(token, "/evidence/" + encodeURIComponent(sourceId) + "/review", { decision });
      setPending((items) => items.filter((item) => item.source_id !== sourceId));
      setMessage(decision === "accepted" ? "Evidence accepted." : "Evidence rejected.");
      if (decision === "accepted") {
        const [accepted, roleGaps] = await Promise.all([
          api<Skill[]>(token, "/skills"),
          api<Gap[]>(token, "/gaps"),
        ]);
        setSkills(accepted);
        setGaps(roleGaps);
      }
    });
  }

  async function refreshRepository() {
    await perform(async () => {
      const result = await api<{ created: number }>(token, "/github/refresh", undefined, "POST");
      setPending(await api<Candidate[]>(token, "/evidence/pending"));
      setMessage(result.created === 0 ? "Repository refreshed. No new candidates." :
        "Repository refreshed. New candidates: " + result.created + ".");
    });
  }

  return (
    <main>
      <header className="hero">
        <h1>SelfStudy AI</h1>
        <p>Career profile and skill evidence</p>
      </header>
      <div className="feedback">
        {error && <p role="alert">{error}</p>}
        {message && <p role="status">{message}</p>}
      </div>
      {!profile ? (
        <section className="panel login">
          <h2>Open your workspace</h2>
          <form onSubmit={load}>
            <label>Owner token<input type="password" value={token} required
              autoComplete="off" onChange={(event) => setToken(event.target.value)} /></label>
            <button disabled={busy}>{busy ? "Opening…" : "Open workspace"}</button>
          </form>
        </section>
      ) : (
        <div className="workspace" aria-busy={busy}>
          <section className="panel">
            <h2>Personal profile</h2>
            <form onSubmit={save}>
              <fieldset disabled={busy}>
                <label>Name<input value={profile.name} maxLength={120}
                  onChange={(event) => setProfile({ ...profile, name: event.target.value })} /></label>
                <label>Institution<input value={profile.institution} maxLength={160}
                  onChange={(event) => setProfile({ ...profile, institution: event.target.value })} /></label>
                <label>Degree<input value={profile.degree} maxLength={100}
                  onChange={(event) => setProfile({ ...profile, degree: event.target.value })} /></label>
                <label>Career goals<textarea value={profile.goals} maxLength={2000}
                  onChange={(event) => setProfile({ ...profile, goals: event.target.value })} /></label>
                <button>Save profile</button>
              </fieldset>
            </form>
            <h3>Target career paths</h3>
            <ul className="paths">{profile.career_paths.map((path) => <li key={path}>{path}</li>)}</ul>
            <h3>GitHub repository</h3>
            {repository ? (
              <>
                <p>{repository}</p>
                <button disabled={busy} onClick={refreshRepository}>Refresh repository</button>
              </>
            ) : <p className="hint">Set SELFSTUDY_GITHUB_REPOSITORY on the backend to enable import.</p>}
          </section>
          <div className="evidence">
            <section className="panel">
              <h2>Review evidence</h2>
              <p className="hint">Accepting a source records evidence for a skill. Fixture sources are synthetic.</p>
              {pending.length === 0 && <p>No evidence awaiting review.</p>}
              {pending.map((item) => (
                <article key={item.source_id}>
                  <h3>{item.skill_name}</h3>
                  <Source evidence={item} />
                  <div className="actions">
                    <button disabled={busy} onClick={() => review(item.source_id, "accepted")}
                      aria-label={"Accept " + item.source_title}>Accept</button>
                    <button className="secondary" disabled={busy} onClick={() => review(item.source_id, "rejected")}
                      aria-label={"Reject " + item.source_title}>Reject</button>
                  </div>
                </article>
              ))}
            </section>
            <section className="panel">
              <h2>Career gaps</h2>
              {gaps.map((gap) => (
                <article key={gap.role}>
                  <h3>{gap.role}</h3>
                  <p><strong>{gap.skill}</strong> · {gap.status === "assessment_needed" ? "Assessment needed" : "Evidence needed"}</p>
                  <p>{gap.rationale}</p>
                  <p><a href={gap.requirement_source}>Requirement reference</a> · {gap.requirement_version}</p>
                  {gap.evidence.map((item) => <Source key={item.source_id} evidence={item} />)}
                </article>
              ))}
            </section>
            <section className="panel">
              <h2>Skills with accepted evidence</h2>
              {skills.length === 0 && <p>Accepted sources will appear here.</p>}
              {skills.map((skill) => (
                <article key={skill.slug}>
                  <h3>{skill.name}</h3>
                  {skill.evidence.map((item) => <Source key={item.source_id} evidence={item} />)}
                </article>
              ))}
            </section>
          </div>
        </div>
      )}
    </main>
  );
}

const root = document.getElementById("root");
if (root) createRoot(root).render(<App />);
