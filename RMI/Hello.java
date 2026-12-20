import java.rmi.*;

public interface Hello extends Remote {
    int add(int a, int b) throws RemoteException;
}
