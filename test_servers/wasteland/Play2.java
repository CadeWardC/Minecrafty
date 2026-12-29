import java.util.*; import net.minecraft.core.*; import net.minecraft.world.entity.*; import net.minecraft.world.phys.*; import net.minecraft.world.*;
/** What came with 0.14. Called by PlayW, whose helpers it uses. */
public class Play2 extends PlayW {
  static boolean run(String s,List<String> L) throws Exception {
    switch(s==null?"":s){ case "rope": runRope(); return true; case "swim": runSwim(); return true; default: return false; }
  }
  static Vec3 at(Entity e){ return on(()->e.position()); }
  static Vec3 bot(){ return on(()->p("Bot").position()); }
  static void sight(String t){ cmd("execute as @e[type=zombie] run damage @s 0.01 wl:nudge by Bot"); }
  static double flat(Vec3 a,Vec3 b){ return Math.hypot(a.x-b.x,a.z-b.z); }

  static void runRope() throws Exception { arena(); as("Bot","tp @s 0.5 100 0.5"); cmd("effect give Bot minecraft:resistance infinite 4 true"); cmd("gamemode survival Bot");
    spawn("roper",.5,100,12.5); hunt(); sight(""); boolean sw=until(200,()->!tagged("wl.swing").isEmpty()); Vec3 b0=bot(); boolean th=until(60,()->!tagged("wl.rope").isEmpty()); ok(sw&&th&&on(()->p("Bot").entityTags().contains("wl.roped")),"it swings the rope, then throws it: "+lastBar());
    Vec3 z0=at(tagged("wl.roper").get(0)); T(40); double mv=flat(b0,bot()); say("after 2 s pulled "+mv); T(60); double m2=flat(b0,bot()); ok(m2>2&&m2<8,"slowly pulled in: "+m2+" blocks in 5 s"); ok(flat(z0,at(tagged("wl.roper").get(0)))<.5,"it stands still meanwhile"); ok(tagged("wl.rope").size()==1,"one rope");
    var d=on(()->((net.minecraft.world.entity.Display.ItemDisplay)tagged("wl.rope").get(0)).position()); say("rope hangs from "+d+" "+on(()->{ var o=new net.minecraft.nbt.CompoundTag(); return net.minecraft.commands.arguments.NbtPathArgument.nbtPath().parse(new com.mojang.brigadier.StringReader("transformation")).get(new net.minecraft.server.commands.data.EntityDataAccessor(tagged("wl.rope").get(0)).getData()).toString(); }));
    boolean end=until(300,()->tagged("wl.rope").isEmpty()); double left=flat(bot(),at(tagged("wl.roper").get(0))); ok(end&&left<3.2,"it lets go right in front of it: "+left); T(5); ok(on(()->!p("Bot").entityTags().contains("wl.roped"))&&tagged("wl.roping").isEmpty(),"both are free"); clean();
    // running away: held back
    home(); spawn("roper",.5,100,10.5); hunt(); sight(""); until(200,()->!tagged("wl.rope").isEmpty()); for(int i=0;i<40;i++){ as("Bot","tp @s ~ ~ ~-.2"); T(1); } double far=flat(bot(),at(tagged("wl.roper").get(0))); ok(far<11.5&&!tagged("wl.rope").isEmpty(),"running for 2 s gets nobody away: "+far);
    // a wall between them
    cmd("fill -8 100 5 8 104 5 obsidian"); boolean w=until(60,()->tagged("wl.rope").isEmpty()); ok(w,"a wall in between cuts it"); clean();
    // killed, shocked, a car, a second Roper
    home(); spawn("roper",.5,100,9.5); hunt(); sight(""); until(200,()->!tagged("wl.rope").isEmpty()); spawn("roper",4.5,100,9.5); hunt(); sight(""); T(60); ok(tagged("wl.rope").size()==1,"never two ropes around one player"); cmd("kill @e[tag=wl.roping]"); T(6); ok(tagged("wl.rope").isEmpty()||on(()->p("Bot").entityTags().contains("wl.roped")),"dead Roper, no rope"); clean();
    home(); spawn("roper",.5,100,9.5); hunt(); sight(""); until(200,()->!tagged("wl.rope").isEmpty()); cmd("execute as @e[tag=wl.roper] at @s run function wl:mob/shock"); T(4); ok(tagged("wl.rope").isEmpty(),"shock rounds make it let go"); clean();
    // up a step, not through a wall
    home(); cmd("fill -8 100 4 8 100 20 stone"); spawn("roper",.5,101,11.5); hunt(); sight(""); until(200,()->!tagged("wl.rope").isEmpty()); boolean up=until(300,()->tagged("wl.rope").isEmpty()); ok(bot().y>100.9&&bot().z>4,"pulled up a step: "+bot()); clean();
    cmd("kill @e[type=item]"); home(); for(int i=0;i<12;i++){ spawn("roper",9.5,100,9.5); cmd("damage @e[tag=wl.roper,limit=1] 500 minecraft:player_attack by Bot"); } T(25); ok(ground("rope")>=3,"12 Ropers drop rope: "+ground("rope")); clean(); }

  static void pool(){ cmd("fill -20 88 -20 20 99 20 stone"); cmd("fill -15 89 -15 15 99 15 water"); }
  static void runSwim() throws Exception { arena(); as("Bot","tp @s 0.5 100 0.5"); cmd("effect give Bot minecraft:resistance infinite 4 true"); cmd("effect give Bot minecraft:water_breathing infinite 0 true"); cmd("gamemode survival Bot"); pool();
    java.util.function.Consumer<double[]> hold=q->as("Bot","tp @s "+q[0]+" "+q[1]+" "+q[2]);
    for(String k:new String[]{"walker","runner","tank","roper","spitter"}){ hold.accept(new double[]{.5,97,-12.5}); spawn(k,.5,97,10.5); hunt(); sight(""); Entity z=zeds().get(0); int n=0; T(20); Vec3 a=at(z); for(;n<40;n++){ hold.accept(new double[]{.5,97,-12.5}); T(1); } double v=flat(a,at(z))/40*20; ok(v>3.8&&v<5.5,k+" swims at "+String.format("%.2f",v)+" blocks a second, a player 5.6"); 
      boolean there=until(200,()->{ hold.accept(new double[]{.5,97,-12.5}); return at(z).distanceTo(bot())<2.2; }); if(!k.equals("roper")&&!k.equals("spitter")) ok(there,k+" gets there: "+at(z)); cmd("kill @e[type=!player]"); T(22); }
    // dives, and comes up
    hold.accept(new double[]{8.5,89.2,.5}); spawn("walker",-8.5,99,.5); hunt(); sight(""); Entity z=zeds().get(0); boolean dn=until(300,()->{ hold.accept(new double[]{8.5,89.2,.5}); return at(z).distanceTo(bot())<2.2; }); ok(dn,"dives down to the bottom: "+at(z)); boolean up=until(300,()->{ hold.accept(new double[]{-8.5,98.3,.5}); return at(z).distanceTo(bot())<2.2; }); ok(up,"and up again: "+at(z)); cmd("kill @e[type=!player]"); T(22);
    // out of the water over the edge
    hold.accept(new double[]{17.5,100,.5}); spawn("walker",0.5,97,.5); hunt(); sight(""); Entity y=zeds().get(0); boolean out=until(400,()->{ hold.accept(new double[]{17.5,100,.5}); return at(y).x>15.8; }); ok(out&&at(y).y>=99.9,"climbs out on land: "+at(y));
    // nobody turns into a drowned
    cmd("kill @e[type=!player]"); T(22); hold.accept(new double[]{.5,97,.5}); spawn("walker",.5,95,1.5); hunt(); sight(""); for(int i=0;i<1000;i+=10){ hold.accept(new double[]{.5,97,.5}); T(10); } ok(on(()->{ for(Entity e:S.overworld().getAllEntities()) if(e.getType().toString().contains("drowned")) return false; return true; }),"50 s under water and still the same zombie"); say(""+zeds().size());
    // ankle deep: it walks
    clean(); cmd("fill -15 100 -15 15 100 15 water"); hold.accept(new double[]{.5,100,-12.5}); spawn("walker",.5,100,10.5); hunt(); sight(""); T(20); Entity q=zeds().get(0); Vec3 a=at(q); T(40); double sh=flat(a,at(q))/2; ok(sh>1.8&&sh<3.5,"in shallow water "+sh+" blocks a second"); clean(); }
}
