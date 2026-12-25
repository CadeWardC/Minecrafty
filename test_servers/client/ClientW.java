// Drives the real Java client for pictures of our screens. Reads commands from the file in -Din, one a line; answers in the log with "CW ".
import java.io.*; import java.nio.file.*; import java.util.*; import java.util.concurrent.*;
import net.minecraft.client.*; import net.minecraft.client.gui.components.*; import net.minecraft.client.gui.components.events.*; import net.minecraft.client.gui.screens.*; import net.minecraft.client.gui.screens.inventory.*;
import net.minecraft.core.*; import net.minecraft.world.*; import net.minecraft.world.inventory.*; import net.minecraft.world.phys.*;
public class ClientW {
  static Minecraft M(){ return Minecraft.getInstance(); }
  static <T> T on(Callable<T> c) throws Exception { CompletableFuture<T> f=new CompletableFuture<>(); M().execute(()->{ try{ f.complete(c.call()); }catch(Throwable t){ f.completeExceptionally(t); } }); return f.get(30,TimeUnit.SECONDS); }
  static void say(String s){ System.out.println("CW "+s); }
  static void find(GuiEventListener g,List<AbstractWidget> out){ if(g instanceof AbstractWidget w) out.add(w); if(g instanceof ContainerEventHandler c) for(GuiEventListener q:c.children()) find(q,out); }
  static java.lang.reflect.Field field(Class<?> c,String n) throws Exception { while(c!=null){ try{ var f=c.getDeclaredField(n); f.setAccessible(true); return f; }catch(NoSuchFieldException e){ c=c.getSuperclass(); } } throw new NoSuchFieldException(n); }
  static void mouse(double x,double y) throws Exception { double s=M().getWindow().getGuiScale(); field(M().mouseHandler.getClass(),"xpos").setDouble(M().mouseHandler,x*s); field(M().mouseHandler.getClass(),"ypos").setDouble(M().mouseHandler,y*s); }
  static String run(String l) throws Exception { String[] a=l.trim().split(" ",2); String r=a.length>1?a[1]:""; String[] w=r.split(" ");
    switch(a[0]){
      case "wait": Thread.sleep(Long.parseLong(r)); return "";
      case "shot": { CompletableFuture<String> f=new CompletableFuture<>(); on(()->{ Screenshot.takeScreenshot(M().gameRenderer.mainRenderTarget(),im->{ try{ im.writeToFile(new File(System.getProperty("out"),r+".png")); f.complete("saved "+r); }catch(Exception e){ f.complete(""+e); } }); return 0; }); return f.get(20,TimeUnit.SECONDS); }
      case "cmd": return on(()->{ M().player.connection.sendCommand(r); return ""; });
      case "look": return on(()->{ M().player.setYRot(Float.parseFloat(w[0])); M().player.setXRot(Float.parseFloat(w[1])); return ""; });
      case "use": return on(()->{ BlockPos p=new BlockPos(Integer.parseInt(w[0]),Integer.parseInt(w[1]),Integer.parseInt(w[2])); return ""+M().gameMode.useItemOn(M().player,InteractionHand.MAIN_HAND,new BlockHitResult(Vec3.atCenterOf(p).add(0,.5,0),Direction.UP,p,false)); });
      case "item": return on(()->""+M().gameMode.useItem(M().player,InteractionHand.MAIN_HAND));
      case "slot": return on(()->{ M().gameMode.handleContainerInput(M().player.containerMenu.containerId,Integer.parseInt(w[0]),Integer.parseInt(w[1]),ContainerInput.valueOf(w[2]),M().player); return ""; });
      case "hover": return on(()->{ var s=(AbstractContainerScreen<?>)M().gui.screen(); var q=s.getMenu().getSlot(Integer.parseInt(r)); mouse(field(s.getClass(),"leftPos").getInt(s)+q.x+8,field(s.getClass(),"topPos").getInt(s)+q.y+8); return ""; });
      case "mouse": return on(()->{ mouse(Double.parseDouble(w[0]),Double.parseDouble(w[1])); return ""; });
      case "esc": return on(()->{ if(M().gui.screen()!=null) M().gui.screen().onClose(); return ""; });
      case "btn": return on(()->{ List<AbstractWidget> l2=new ArrayList<>(); for(var c:M().gui.screen().children()) find(c,l2); for(var b:l2) if(b.getMessage().getString().contains(r)&&b instanceof AbstractButton q){ q.onPress(new net.minecraft.client.input.KeyEvent(257,28,0,false)); return "pressed "+b.getMessage().getString(); } return "no button; there are "+l2.stream().map(b->b.getMessage().getString()).toList(); });
      case "screen": return on(()->{ var s=M().gui.screen(); return s==null?"none":s.getClass().getSimpleName()+" "+s.getTitle().getString(); });
      case "menu": return on(()->{ StringBuilder b=new StringBuilder(); int i=0; for(Slot s:M().player.containerMenu.slots){ if(s.hasItem()) b.append(i).append("=").append(s.getItem().getCount()).append("x").append(s.getItem().getHoverName().getString()).append(", "); i++; } return b+" cursor "+M().player.containerMenu.getCarried(); });
      case "scale": return on(()->{ M().options.guiScale().set(Integer.parseInt(r)); M().resizeGui(); return ""; });
      case "quit": on(()->{ M().stop(); return 0; }); return "bye";
    } return "?"; }
  public static void main(String[] a) throws Exception {
    Thread t=new Thread(()->{ try{ Path in=Path.of(System.getProperty("in")); int n=0; while(true){ Thread.sleep(50); if(!Files.exists(in)) continue; List<String> ls=Files.readAllLines(in); while(n<ls.size()){ String l=ls.get(n++); if(l.isBlank()) continue; try{ say(l+" -> "+run(l)); }catch(Throwable e){ say(l+" -> "+e+" "+(e.getCause()==null?"":e.getCause())); } } } }catch(Exception e){ e.printStackTrace(); } }); t.setDaemon(true); t.start();
    net.minecraft.client.main.Main.main(a);
  }
}
