static class Singleton {

    private static volatile Singleton uniqueInstance = null;

    private String value = null;

    private Singleton() {
        this.value = "";
    }

    public static Singleton getInstance() {
        if (uniqueInstance == null) {
            uniqueInstance = new Singleton();
        }

        return uniqueInstance;
    }

    public String getValue() {
        return this.value;

    }

    public void setValue(String value) {
        this.value = value;
    }
    
}
