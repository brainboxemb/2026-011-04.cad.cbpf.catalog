$fn = 50;

/* [Instellingen] */
view_mode = "exploded"; // [exploded, assembled, base_only, clamp_only, drill_template, drill_template_L, drill_template_R]

/* [PCB Afmetingen] */
pcb_l = 64; pcb_w = 25; pcb_h = 1.65;
rj_l = 18;  rj_w = 14;  rj_h = 13; 
rj_y_offset = 0.5; 
hole_y_offset = -0.5; 

/* [Houder Instellingen] */
base_h = 2;       
spacer_h = 2;         
ext_x = 9;            
overlap = 10; 
marge = 0.3; 
t_vlees = 5.35; 

/* [Boormal Instellingen] */
drill_bit_d = 2.3; 
drill_bush_h = 10; 
outer_bus_x_off = 3.5; 

/* [Hardware & Hout] */
wood_h = 12; screw_l = 20; washer_h = 1.0; washer_d = 8.0; screw_d = 3.2;

// --- BEREKENINGEN ---
pcb_z_pos = base_h + spacer_h; 
total_clamp_h = pcb_z_pos + pcb_h + t_vlees; 
off = (view_mode == "exploded") ? 25 : 0;

// --- WEERGAVE LOGICA ---

if (view_mode == "drill_template") {
    boormal();
} else if (view_mode == "drill_template_L") {
    intersection() {
        boormal();
        translate([-(pcb_l/2 + ext_x + 1), -50, -1]) cube([pcb_l/2 + ext_x - 18, 100, 100]);
    }
} else if (view_mode == "drill_template_R") {
    intersection() {
        boormal();
        translate([18, -50, -1]) cube([pcb_l/2 + ext_x + 1, 100, 100]);
    }
} else {
    if (view_mode == "exploded" || view_mode == "assembled") {
        color("Sienna", 0.4) translate([0, 0, -wood_h/2]) difference() {
            cube([pcb_l + 40, pcb_w + 30, wood_h], center=true);
            translate([5, -rj_w/2 + rj_y_offset, -1]) cube([rj_l, rj_w, wood_h + 2]);
            translate([-5 - rj_l, -rj_w/2 + rj_y_offset, -1]) cube([rj_l, rj_w, wood_h + 2]);
        }
        translate([0, 0, off * 0.5]) houder_base();
        translate([0, 0, pcb_z_pos + off * 1.5]) pcb_met_rj45();
        translate([-pcb_l/2, 0, off * 2.5]) klem_definitief("L");
        translate([pcb_l/2, 0, off * 2.5]) klem_definitief("R");
        
        // --- Hardware Rendering Hersteld ---
        for(x_sign = [-1, 1]) {
            render_hardware(x_sign * (pcb_l/2 - 4), hole_y_offset);
            render_hardware(x_sign * (pcb_l/2 + outer_bus_x_off), 6);
            render_hardware(x_sign * (pcb_l/2 + outer_bus_x_off), -6);
        }
    }
    if (view_mode == "base_only") houder_base();
    if (view_mode == "clamp_only") {
        translate([-15, 0, 0]) klem_definitief("L");
        translate([15, 0, 0]) klem_definitief("R");
    }
}

// --- MODULES ---

module boormal() {
    s_h = base_h + 3 + pcb_h; 
    mal_l_half = (pcb_l/2 + ext_x);
    mark_12 = mal_l_half - 12; 
    mark_6 = mal_l_half - 6; 

    color("Crimson") difference() {
        union() {
            translate([-mal_l_half, -pcb_w/2, 0]) cube([pcb_l + 2*ext_x, pcb_w, base_h]);
            for(x_sign = [-1, 1]) {
                translate([x_sign * (pcb_l/2 - 4), hole_y_offset, 0]) cylinder(d=8, h=s_h);
                translate([x_sign * (pcb_l/2 + outer_bus_x_off), 6, 0]) cylinder(d=8, h=drill_bush_h);
                translate([x_sign * (pcb_l/2 + outer_bus_x_off), -6, 0]) cylinder(d=8, h=drill_bush_h);
            }
        }
        for(x_sign = [-1, 1]) {
            translate([x_sign * (pcb_l/2 - 4), hole_y_offset, -1]) cylinder(d=3.4, h=s_h + 2);
            translate([x_sign * (pcb_l/2 + outer_bus_x_off), 6, -1]) cylinder(d=drill_bit_d, h=drill_bush_h + 2);
            translate([x_sign * (pcb_l/2 + outer_bus_x_off), -6, -1]) cylinder(d=drill_bit_d, h=drill_bush_h + 2);
            translate([x_sign * (pcb_l/2 - 4), hole_y_offset, -0.1]) cylinder(d=5, h=0.6);
            translate([x_sign * (pcb_l/2 + outer_bus_x_off), 6, -0.1]) cylinder(d=drill_bit_d+1.5, h=0.6);
            translate([x_sign * (pcb_l/2 + outer_bus_x_off), -6, -0.1]) cylinder(d=drill_bit_d+1.5, h=0.6);
        }
        for(x_sign = [-1, 1], y_sign = [-1, 1]) {
            translate([x_sign * mark_12, y_sign * pcb_w/2, base_h/2]) rotate(45) cube([1.5, 1.5, base_h + 2], center=true);
            translate([x_sign * mark_12, y_sign * pcb_w/2, -0.1]) rotate(45) cube([2.5, 2.5, 1.0], center=true);
            translate([x_sign * mark_6, y_sign * pcb_w/2, base_h/2]) cylinder(d=1.5, h=base_h + 2, center=true);
            translate([x_sign * mark_6, y_sign * pcb_w/2, -0.1]) sphere(d=2);
        }
        translate([5, -rj_w/2 + rj_y_offset, -1]) cube([rj_l, rj_w, base_h + 2]);
        translate([-5 - rj_l, -rj_w/2 + rj_y_offset, -1]) cube([rj_l, rj_w, base_h + 2]);
    }
}

module klem_definitief(type="R") {
    color("Orange") difference() {
        union() {
            x_start = (type == "R") ? 0 : -ext_x;
            translate([x_start, -pcb_w/2 - 3, 0]) cube([ext_x, pcb_w + 6, total_clamp_h]);
            x_oor = (type == "R") ? -4 : 4;
            translate([x_oor, hole_y_offset, pcb_z_pos]) cylinder(d=10, h=total_clamp_h - pcb_z_pos);
            x_brug = (type == "R") ? -4 : 0;
            translate([x_brug, hole_y_offset - 5, pcb_z_pos]) cube([4, 10, total_clamp_h - pcb_z_pos]);
        }
        x_env = (type == "R") ? -1 : -ext_x - 1;
        translate([x_env, -pcb_w/2 - marge, -0.05]) cube([ext_x + 2, pcb_w + 2*marge, base_h + 0.1]);
        x_bus = (type == "R") ? outer_bus_x_off : -outer_bus_x_off;
        translate([x_bus, 6, -0.05]) cylinder(d=7 + 2*marge, h=pcb_z_pos + 0.1);
        translate([x_bus, -6, -0.05]) cylinder(d=7 + 2*marge, h=pcb_z_pos + 0.1);
        x_pcb = (type == "R") ? -overlap : 0;
        translate([x_pcb, -pcb_w/2 - marge, pcb_z_pos]) cube([overlap + 0.1, pcb_w + 2*marge, pcb_h + 0.1]);
        translate([(type == "R" ? -4 : 4), hole_y_offset, -1]) cylinder(d=3.5, h=50);
        translate([x_bus, 6, -1]) cylinder(d=3.5, h=50);
        translate([x_bus, -6, -1]) cylinder(d=3.5, h=50);
        
        x_text = (type == "R") ? 4.5 : -4.5;
        translate([x_text, 0, total_clamp_h - 0.6]) 
            linear_extrude(1) text(type, size=5, halign="center", valign="center", font="Arial:style=Bold");
    }
}

module houder_base() {
    color("DodgerBlue") difference() {
        union() {
            translate([-(pcb_l/2 + ext_x), -pcb_w/2, 0]) cube([pcb_l + 2*ext_x, pcb_w, base_h]);
            for(x_sign = [-1, 1]) {
                translate([x_sign * (pcb_l/2 - 4), hole_y_offset, 0]) cylinder(d=8, h=pcb_z_pos);
                translate([x_sign * (pcb_l/2 + outer_bus_x_off), 6, 0]) cylinder(d=7, h=pcb_z_pos);
                translate([x_sign * (pcb_l/2 + outer_bus_x_off), -6, 0]) cylinder(d=7, h=pcb_z_pos);
            }
        }
        // Het gat aan de zijkant: 20mm breed (X) en 15mm diep (Y)
        // Positionering: gecentreerd op X (0), aan de bovenkant van de plaat (Y)
        translate([-10, pcb_w/2 - 14, -1]) cube([20, 15, base_h + 2]);
        
        translate([5, -rj_w/2 + rj_y_offset, -1]) cube([rj_l, rj_w, base_h + 2]);
        translate([-5 - rj_l, -rj_w/2 + rj_y_offset, -1]) cube([rj_l, rj_w, base_h + 2]);
        for(x_sign = [-1, 1]) {
            translate([x_sign * (pcb_l/2 - 4), hole_y_offset, -1]) cylinder(d=3.4, h=20);
            translate([x_sign * (pcb_l/2 + outer_bus_x_off), 6, -1]) cylinder(d=3.4, h=20);
            translate([x_sign * (pcb_l/2 + outer_bus_x_off), -6, -1]) cylinder(d=3.4, h=20);
        }
    }
}



module pcb_met_rj45() {
    color("forestgreen", 0.6) translate([-pcb_l/2, -pcb_w/2, 0]) cube([pcb_l, pcb_w, pcb_h]);
    color("silver") {
        translate([5, -rj_w/2 + rj_y_offset, -rj_h]) cube([rj_l, rj_w, rj_h]);
        translate([-5 - rj_l, -rj_w/2 + rj_y_offset, -rj_h]) cube([rj_l, rj_w, rj_h]);
    }
}

module render_hardware(x, y) {
    z_top = total_clamp_h + off * 4;
    translate([x, y, z_top]) color("DarkGray") cylinder(d=washer_d, h=washer_h);
    translate([x, y, z_top + washer_h + off * 2]) color("Silver") {
        translate([0,0,-screw_l]) cylinder(d=screw_d, h=screw_l);
        cylinder(d=6.5, h=2.5);
    }
}
