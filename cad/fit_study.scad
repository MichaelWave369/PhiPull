// STATIC ENVELOPE STUDY ONLY. Not a functional assembly, guard or adapter.
include <fit_parameters.scad>
$fn = 64;
exploded = false;
spread = exploded ? 40 : 0;
show_drill = true;
show_cover_envelope = true;

module drum(x,y,z,d,w,shift=0) {
    translate([x,y,z+shift])
        rotate([0,90,0]) cylinder(d=d,h=w,center=true);
}
module base() {
    translate([0,0,-base_thickness/2])
        cube([base_length,base_width,base_thickness],center=true);
}
color("SlateGray") base();
color("SteelBlue")
    drum(capstan_x,capstan_y,capstan_z,capstan_diameter,capstan_width,spread);
color("LightSteelBlue")
    drum(collector_x,collector_y,collector_z,collector_diameter,collector_width,spread*2);
// Separate nonfunctional limiter envelope. No shafts or couplings.
color("Orange") drum(-52,capstan_y,capstan_z,42,24,spread);
if (show_drill)
    color("DimGray") translate([-120,capstan_y,capstan_z])
        cube([100,70,65],center=true);
// Clear volume for design discussion only, not a printable guard.
if (show_cover_envelope)
    %translate([0,0,62+spread*3]) cube([158,188,124],center=true);
