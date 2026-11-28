// NONFUNCTIONAL STATIC ENVELOPES ONLY. No powered use.
$fn = 64;
capstan_d = 60;
collector_d = 90;
base_x = 160;
base_y = 115;
assert(capstan_d > 0 && collector_d > 0);
assert(base_x >= 160 && base_y >= 115);
module drum(d, w) {
    rotate([0,90,0]) cylinder(d=d,h=w,center=true);
}
color("SlateGray") translate([0,0,-4]) cube([base_x,base_y,8],center=true);
color("DimGray") translate([-105,0,45]) cube([85,65,60],center=true);
color("Orange") translate([-48,0,45]) drum(40,24);
color("SteelBlue") translate([0,0,45]) drum(capstan_d,34);
color("LightSteelBlue") translate([50,0,48]) drum(collector_d,32);
color("LightSteelBlue",0.2) translate([18,0,50]) cube([112,102,100],center=true);
// Indicative line path, not an engineered guide.
color("SeaGreen") translate([0,-64,75]) rotate([90,0,0]) cylinder(d=2,h=60,center=true);
