import java.awt.*;
import java.applet.*;
import java.awt.event.*;

public class AppletName3 extends Applet implements Runnable
{
    Thread t = null;
    
    public void start()
    {
        t = new Thread(this);
        t.start();
    }
    
    public void run()
    {
       // your code goes here
    }
    public void paint(Graphics g) {
       // your code goes here
    }
}