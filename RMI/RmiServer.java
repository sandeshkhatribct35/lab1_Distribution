import java.rmi.registry.*;

public class RmiServer {
    public static void main(String[] args) throws Exception {
        Registry r = LocateRegistry.createRegistry(1099);
        r.rebind("HelloService", new HelloImpl());
        System.out.println("RMI server ready");
    }
}
