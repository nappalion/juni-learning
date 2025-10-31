import java.awt.*;
import java.applet.*;
import java.awt.event.*;

public class AppletName2 extends Applet implements KeyListener
{
    public void init()
    {
        addKeyListener(this);
    }
    
    public void keyPressed(KeyEvent e)
    {
        // your code goes here
    }
    
    public void keyReleased (KeyEvent e) {}
    
    public void keyTyped (KeyEvent e) {}

    public void paint(Graphics g) {
        // your code goes here
    }
}