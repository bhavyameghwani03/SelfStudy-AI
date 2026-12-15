// Standalone fixture for the live GitHub language import.
public record StudySession(String topic, int minutes) {
    public StudySession {
        if (topic == null || topic.isBlank()) {
            throw new IllegalArgumentException("Enter a study topic.");
        }
        if (minutes <= 0) {
            throw new IllegalArgumentException("Study time must be positive.");
        }
        topic = topic.strip();
    }

    public static void main(String[] args) {
        var session = new StudySession("Java fundamentals", 25);
        System.out.printf("Study session: %s (%d minutes)%n", session.topic(), session.minutes());
    }
}
