import java.rmi.registry.*;

public class RmiClient {
    public static void main(String[] args) throws Exception {
        Registry r = LocateRegistry.getRegistry("localhost", 1099);
        Hello h = (Hello) r.lookup("HelloService");
        System.out.println("5 + 3 = " + h.add(5, 3));
    }
}
