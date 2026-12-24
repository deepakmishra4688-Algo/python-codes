import math
import random
import pygame

# Window settings
WIDTH, HEIGHT = 1024, 680
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Realistic Animated Rose — Red, Pink, White & 3D Views")
clock = pygame.time.Clock()

# Constants
GOLDEN_ANGLE = math.pi * (3.0 - math.sqrt(5.0))

# Color Palettes
PALETTES = {
    "RED": {
        "name": "Deep Velvet Red",
        "bg_top": (22, 12, 18),
        "bg_mid": (48, 16, 28),
        "bg_bot": (14, 8, 12),
        "glow": (180, 25, 45),
        "petal_base": (80, 5, 18),
        "petal_mid": (175, 18, 44),
        "petal_tip": (245, 40, 75),
        "petal_highlight": (255, 135, 155),
        "stem_base": (25, 55, 32),
        "stem_leaf": (45, 110, 62),
    },
    "PINK": {
        "name": "Blush Pink",
        "bg_top": (24, 18, 28),
        "bg_mid": (56, 32, 48),
        "bg_bot": (16, 12, 18),
        "glow": (220, 110, 140),
        "petal_base": (140, 35, 68),
        "petal_mid": (230, 115, 145),
        "petal_tip": (255, 180, 202),
        "petal_highlight": (255, 230, 240),
        "stem_base": (32, 64, 38),
        "stem_leaf": (55, 120, 70),
    },
    "WHITE": {
        "name": "Pure White & Ivory",
        "bg_top": (16, 22, 28),
        "bg_mid": (36, 45, 55),
        "bg_bot": (12, 16, 20),
        "glow": (210, 215, 235),
        "petal_base": (155, 148, 125),
        "petal_mid": (235, 228, 205),
        "petal_tip": (250, 248, 240),
        "petal_highlight": (255, 255, 255),
        "stem_base": (38, 62, 44),
        "stem_leaf": (62, 115, 78),
    }
}

palette_keys = ["RED", "PINK", "WHITE"]


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


def lerp_color(c1, c2, t: float):
    t = max(0.0, min(1.0, t))
    return tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3))


class InteractiveRoseAnimation:
    def __init__(self):
        self.p_idx = 0
        self.palette = PALETTES[palette_keys[self.p_idx]]
        
        # View angle parameters (0.0 = Top-Down, 1.0 = Side Angle)
        self.target_view = 1.0  # Starts at side-angle
        self.current_view = 1.0
        
        # Animation states
        self.t = 0.0
        self.bloom_target = 0.85
        self.bloom_current = 0.85
        self.wind_strength = 1.0
        self.moon_mode = False
        self.auto_rotate = True
        self.rot_offset = 0.0
        
        # GUI Font
        self.font_title = pygame.font.SysFont("Helvetica", 20, bold=True)
        self.font_btn = pygame.font.SysFont("Helvetica", 14, bold=True)
        self.font_sub = pygame.font.SysFont("Helvetica", 13)

        # Particle effects (floating pollen)
        random.seed(42)
        self.particles = [
            {
                "x": random.uniform(50, WIDTH - 50),
                "y": random.uniform(50, HEIGHT - 50),
                "size": random.uniform(1.5, 3.2),
                "speed": random.uniform(0.3, 0.8),
                "phase": random.uniform(0, math.tau),
            }
            for _ in range(35)
        ]

        # Dewdrops fixed positions on petals
        self.dewdrops = [
            {"u": 0.42, "theta": 1.2, "r": 4.5, "phase": 0.0},
            {"u": 0.58, "theta": -0.8, "r": 5.2, "phase": 1.5},
            {"u": 0.72, "theta": 2.1, "r": 3.8, "phase": 2.8},
            {"u": 0.85, "theta": -1.9, "r": 5.8, "phase": 4.1},
            {"u": 0.92, "theta": 0.4, "r": 4.2, "phase": 0.7},
            {"u": 0.65, "theta": 3.0, "r": 5.0, "phase": 3.3},
        ]

    def draw_backdrop(self, surf: pygame.Surface):
        # Gradient background
        top = self.palette["bg_top"] if not self.moon_mode else (10, 14, 22)
        mid = self.palette["bg_mid"] if not self.moon_mode else (22, 28, 42)
        bot = self.palette["bg_bot"] if not self.moon_mode else (8, 10, 14)

        for y in range(HEIGHT):
            u = y / (HEIGHT - 1)
            col = lerp_color(top, mid, u / 0.65) if u < 0.65 else lerp_color(mid, bot, (u - 0.65) / 0.35)
            pygame.draw.line(surf, col, (0, y), (WIDTH, y))

        # Soft atmospheric radial glow behind rose
        glow_surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        cx, cy = WIDTH // 2, int(HEIGHT * 0.44)
        glow_col = self.palette["glow"] if not self.moon_mode else (120, 160, 210)
        for r, alpha in [(280, 22), (180, 38), (100, 65)]:
            pygame.draw.circle(glow_surf, (*glow_col, alpha), (cx, cy), r)
        surf.blit(glow_surf, (0, 0))

    def draw_leaves_and_stem(self, surf: pygame.Surface, cx: float, cy: float, view: float, sway: float):
        # Only draw stem when viewed from Side-Angle
        if view < 0.15:
            return

        stem_alpha = int(255 * (view ** 1.5))
        base_col = self.palette["stem_base"]
        leaf_col = self.palette["stem_leaf"]

        # Curved stem line points
        stem_top_x, stem_top_y = cx, cy + 22
        stem_bot_x, stem_bot_y = WIDTH * 0.5 + 10, HEIGHT + 20
        ctrl_x = WIDTH * 0.5 + sway * 0.7
        ctrl_y = lerp(stem_top_y, stem_bot_y, 0.52)

        pts = []
        for i in range(25):
            u = i / 24
            bx = (1 - u) ** 2 * stem_top_x + 2 * (1 - u) * u * ctrl_x + u ** 2 * stem_bot_x
            by = (1 - u) ** 2 * stem_top_y + 2 * (1 - u) * u * ctrl_y + u ** 2 * stem_bot_y
            pts.append((bx, by))

        stem_surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        pygame.draw.lines(stem_surf, (*base_col, stem_alpha), False, pts, 12)
        pygame.draw.lines(stem_surf, (*leaf_col, stem_alpha), False, pts, 5)

        # Drawing thorns and serrated leaves
        for leaf_x, leaf_y, angle, scale, flip in [
            (pts[9][0] - 62, pts[9][1] - 8, 155, 1.0, False),
            (pts[14][0] + 68, pts[14][1] - 14, 22, 1.1, True),
        ]:
            lw, lh = int(140 * scale), int(68 * scale)
            lsurf = pygame.Surface((lw + 30, lh + 30), pygame.SRCALPHA)
            lcx, lcy = lsurf.get_width() // 2, lsurf.get_height() // 2
            
            # Leaf polygon
            lpts = []
            for i in range(17):
                t = i / 16
                px = lerp(15, lw + 15, t)
                wave = 1.0 + 0.08 * math.sin(t * math.pi * 9) * math.sin(t * math.pi)
                py = lcy - math.sin(t * math.pi) * (lh * 0.44) * wave
                lpts.append((px, py))
            for i in range(16, -1, -1):
                t = i / 16
                px = lerp(15, lw + 15, t)
                wave = 1.0 + 0.08 * math.sin(t * math.pi * 9) * math.sin(t * math.pi)
                py = lcy + math.sin(t * math.pi) * (lh * 0.44) * wave
                lpts.append((px, py))

            pygame.draw.polygon(lsurf, (*base_col, stem_alpha), lpts)
            pygame.draw.polygon(lsurf, (*leaf_col, int(stem_alpha * 0.7)), lpts, width=2)
            pygame.draw.line(lsurf, (115, 185, 120, stem_alpha), (15, lcy), (lw + 15, lcy), 2)

            rot = pygame.transform.rotozoom(lsurf, angle + math.sin(self.t * 1.4) * 4, 1.0)
            rect = rot.get_rect(center=(leaf_x, leaf_y))
            stem_surf.blit(rot, rect)

        surf.blit(stem_surf, (0, 0))

    def render_3d_rose(self, surf: pygame.Surface, cx: float, cy: float):
        """Renders 3D phyllotaxis rose petals based on view angle (Top-Down to Side Angle)."""
        view = self.current_view  # 0.0 = Top Down, 1.0 = Side Angle
        bloom = self.bloom_current
        breath = 1.0 + 0.025 * math.sin(self.t * 2.2)

        num_petals = 45
        petal_data = []

        # Perspective projection settings
        # Camera pitch: 0 degrees (top-down) -> 64 degrees (side-angle)
        pitch = lerp(0.0, math.radians(64), view)
        cos_p, sin_p = math.cos(pitch), math.sin(pitch)

        # Generate 3D geometry of each petal
        for i in range(num_petals):
            u = i / (num_petals - 1)  # 0 (center) -> 1 (outer)

            # Golden spiral angle + rotation
            theta = i * GOLDEN_ANGLE + self.rot_offset + math.sin(self.t * 0.6) * 0.03

            # Radius from center (3D cone/bowl)
            r_3d = lerp(12, 138, u ** 0.82) * bloom * breath
            
            # 3D Height (z): outer petals are lower/flatter, inner petals upright and high
            z_3d = lerp(32, -38, u ** 0.7) * (1.1 - 0.3 * bloom)

            # Local 3D coordinate of petal anchor
            x_3d = math.cos(theta) * r_3d
            y_3d = math.sin(theta) * r_3d

            # 3D rotation (tilt) around X-axis for viewing angle
            proj_x = x_3d
            proj_y = y_3d * cos_p - z_3d * sin_p
            depth_z = y_3d * sin_p + z_3d * cos_p

            # Petal size
            length = lerp(26, 128, u ** 0.75) * breath * (0.85 + 0.15 * bloom)
            width = lerp(22, 115, u ** 0.78) * breath * (0.85 + 0.15 * bloom)

            petal_data.append({
                "i": i,
                "u": u,
                "x": cx + proj_x,
                "y": cy + proj_y,
                "z_depth": depth_z,
                "theta": theta,
                "length": length,
                "width": width,
            })

        # Painter's Algorithm: Sort by projected depth so back petals render first
        petal_data.sort(key=lambda p: p["z_depth"])

        # Draw petals
        for p in petal_data:
            u = p["u"]
            i = p["i"]

            # Smooth petal shape
            pts = []
            steps = 14
            # Normal angle of petal facing outward
            petal_facing = p["theta"] + math.sin(self.t * 1.5 + i) * 0.03
            
            # Petal tilt adapts to viewing angle
            petal_pitch = lerp(-math.pi / 2, petal_facing - math.pi / 2, view * 0.9)

            for step in range(steps + 1):
                progress = step / steps
                ang = progress * math.pi
                profile = math.sin(ang) ** 0.75
                # Petal flare
                cleft = 1.0 - 0.12 * math.exp(-((progress - 0.5) * 8.0) ** 2)
                lx = -profile * (p["width"] * 0.5)
                ly = -progress * p["length"] * cleft
                
                rx = lx * math.cos(petal_pitch) - ly * math.sin(petal_pitch) + p["x"]
                ry = lx * math.sin(petal_pitch) * cos_p + ly * math.cos(petal_pitch) * cos_p + p["y"]
                pts.append((rx, ry))

            for step in range(steps, -1, -1):
                progress = step / steps
                ang = progress * math.pi
                profile = math.sin(ang) ** 0.75
                cleft = 1.0 - 0.12 * math.exp(-((progress - 0.5) * 8.0) ** 2)
                lx = profile * (p["width"] * 0.5)
                ly = -progress * p["length"] * cleft
                
                rx = lx * math.cos(petal_pitch) - ly * math.sin(petal_pitch) + p["x"]
                ry = lx * math.sin(petal_pitch) * cos_p + ly * math.cos(petal_pitch) * cos_p + p["y"]
                pts.append((rx, ry))

            # Petal Color Shading
            c_base = lerp_color(self.palette["petal_base"], self.palette["petal_mid"], u)
            c_mid = lerp_color(self.palette["petal_mid"], self.palette["petal_tip"], u)
            c_tip = lerp_color(self.palette["petal_tip"], self.palette["petal_highlight"], u)

            # Draw Base and shaded layers
            pygame.draw.polygon(surf, c_base, pts)
            
            # Inner body layer
            inner_pts = [(lerp(px, p["x"], 0.22), lerp(py, p["y"] - p["length"] * 0.4 * cos_p, 0.18)) for px, py in pts]
            pygame.draw.polygon(surf, c_mid, inner_pts)

            # Highlighted delicate rim
            rim_pts = [(lerp(px, p["x"], 0.08), lerp(py, p["y"] - p["length"] * 0.6 * cos_p, 0.08)) for px, py in pts]
            pygame.draw.polygon(surf, c_tip, rim_pts, width=2)

            # Dewdrops on this petal if matched
            for d in self.dewdrops:
                if abs(d["u"] - u) < 0.035 and abs(d["theta"] - p["theta"] % math.tau) < 0.6:
                    shimmer = 0.8 + 0.2 * math.sin(self.t * 3.5 + d["phase"])
                    dr = d["r"] * shimmer
                    dx = p["x"] + math.cos(p["theta"]) * (p["width"] * 0.18)
                    dy = p["y"] - p["length"] * 0.35 * cos_p
                    
                    pygame.draw.circle(surf, (225, 245, 255), (int(dx), int(dy)), int(dr))
                    pygame.draw.circle(surf, (255, 255, 255), (int(dx - dr * 0.3), int(dy - dr * 0.3)), max(1, int(dr * 0.4)))

        # Very inner deep bud shadow core
        pygame.draw.circle(surf, self.palette["petal_base"], (int(cx), int(cy - 6 * cos_p)), 9)

    def draw_particles(self, surf: pygame.Surface):
        for p in self.particles:
            px = p["x"] + math.sin(self.t * p["speed"] + p["phase"]) * 20
            py = p["y"] - (self.t * sp_mult) % HEIGHT
            if py < 0:
                py += HEIGHT

            alpha = int(70 + 80 * (0.5 + 0.5 * math.sin(self.t * 2.0 + p["phase"])))
            col = self.palette["petal_highlight"] if not self.moon_mode else (200, 225, 255)

            p_surf = pygame.Surface((12, 12), pygame.SRCALPHA)
            pygame.draw.circle(p_surf, (*col, alpha), (6, 6), int(p["size"]))
            surf.blit(p_surf, (px - 6, py - 6))

    def draw_ui(self, surf: pygame.Surface):
        # Semi-transparent Control Panel
        panel = pygame.Surface((280, 245), pygame.SRCALPHA)
        pygame.draw.rect(panel, (15, 12, 20, 210), (0, 0, 280, 245), border_radius=10)
        pygame.draw.rect(panel, (120, 140, 160, 110), (0, 0, 280, 245), width=2, border_radius=10)

        # Title
        t_text = self.font_title.render("ROSE ANIMATION MASTER", True, (255, 235, 180))
        panel.blit(t_text, (18, 14))

        # Palette Selector Buttons
        p_label = self.font_sub.render("COLOR PALETTE: (Key: C)", True, (180, 180, 180))
        panel.blit(p_label, (18, 48))

        pal_names = ["VELVET RED", "BLUSH PINK", "PURE WHITE"]
        for idx, name in enumerate(pal_names):
            bx, by, bw, bh = 18 + idx * 82, 68, 76, 26
            active = (idx == self.p_idx)
            btn_col = (185, 30, 60) if idx == 0 else ((235, 120, 150) if idx == 1 else (225, 220, 205))
            text_col = (255, 255, 255) if idx != 2 else (20, 25, 30)

            pygame.draw.rect(panel, btn_col if active else (40, 35, 45), (bx, by, bw, bh), border_radius=5)
            if active:
                pygame.draw.rect(panel, (255, 255, 255), (bx, by, bw, bh), width=2, border_radius=5)
            
            b_txt = self.font_btn.render(name.split()[0], True, text_col if active else (180, 180, 180))
            panel.blit(b_txt, (bx + (bw - b_txt.get_width()) // 2, by + 5))

        # View Selector Buttons
        v_label = self.font_sub.render("VIEW ANGLE: (Key: V)", True, (180, 180, 180))
        panel.blit(v_label, (18, 106))

        views = [("SIDE VIEW", 1.0), ("TOP-DOWN", 0.0)]
        for idx, (v_name, v_val) in enumerate(views):
            bx, by, bw, bh = 18 + idx * 122, 126, 115, 26
            active = (abs(self.target_view - v_val) < 0.1)
            pygame.draw.rect(panel, (60, 95, 140) if active else (40, 35, 45), (bx, by, bw, bh), border_radius=5)
            if active:
                pygame.draw.rect(panel, (255, 255, 255), (bx, by, bw, bh), width=2, border_radius=5)

            v_txt = self.font_btn.render(v_name, True, (255, 255, 255) if active else (180, 180, 180))
            panel.blit(v_txt, (bx + (bw - v_txt.get_width()) // 2, by + 5))

        # Mode Toggles (Time / Rotation)
        m_label = self.font_sub.render("CONTROLS: (Key: T / R)", True, (180, 180, 180))
        panel.blit(m_label, (18, 166))

        # Time Button
        t_str = "MOONLIGHT 🌙" if self.moon_mode else "SUNLIGHT ☀️"
        pygame.draw.rect(panel, (45, 65, 85) if self.moon_mode else (180, 120, 30), (18, 186, 115, 26), border_radius=5)
        t_btn_txt = self.font_btn.render(t_str, True, (255, 255, 255))
        panel.blit(t_btn_txt, (18 + (115 - t_btn_txt.get_width()) // 2, 191))

        # Rotation Button
        r_str = "AUTO ROTATE" if self.auto_rotate else "STILL"
        pygame.draw.rect(panel, (60, 110, 60) if self.auto_rotate else (60, 60, 60), (142, 186, 118, 26), border_radius=5)
        r_btn_txt = self.font_btn.render(r_str, True, (255, 255, 255))
        panel.blit(r_btn_txt, (142 + (118 - r_btn_txt.get_width()) // 2, 191))

        # Render status at bottom left
        status_str = f"Active: {self.palette['name']} | View: {'Side Angle' if self.current_view > 0.5 else 'Top-Down'}"
        status_txt = self.font_sub.render(status_str, True, (210, 220, 230))
        panel.blit(status_txt, (18, 222))

        surf.blit(panel, (25, 25))

    def handle_click(self, pos):
        px, py = pos[0] - 25, pos[1] - 25  # Relative to panel
        if 0 <= px <= 280 and 0 <= py <= 245:
            # Color buttons
            for idx in range(3):
                bx, by, bw, bh = 18 + idx * 82, 68, 76, 26
                if bx <= px <= bx + bw and by <= py <= by + bh:
                    self.p_idx = idx
                    self.palette = PALETTES[palette_keys[self.p_idx]]
            # View buttons
            views = [1.0, 0.0]
            for idx, v_val in enumerate(views):
                bx, by, bw, bh = 18 + idx * 122, 126, 115, 26
                if bx <= px <= bx + bw and by <= py <= by + bh:
                    self.target_view = v_val
            # Sunlight/Moonlight button
            if 18 <= px <= 18 + 115 and 186 <= py <= 186 + 26:
                self.moon_mode = not self.moon_mode
            # Auto-rotate button
            if 142 <= px <= 142 + 118 and 186 <= py <= 186 + 26:
                self.auto_rotate = not self.auto_rotate

    def update(self, dt):
        self.t += dt
        
        # Smooth view transition (Top-Down <-> Side-Angle)
        self.current_view = lerp(self.current_view, self.target_view, dt * 4.2)

        # Smooth bloom pulse
        self.bloom_current = lerp(self.bloom_current, self.bloom_target + 0.05 * math.sin(self.t * 0.7), dt * 1.5)

        # Slow automatic rotation if enabled
        if self.auto_rotate:
            self.rot_offset += dt * 0.16


# Global speed multiplier for particles
sp_mult = 30.0

def main():
    anim = InteractiveRoseAnimation()
    running = True

    while running:
        dt = clock.tick(30) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    anim.handle_click(event.pos)
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_c:  # Cycle palette
                    anim.p_idx = (anim.p_idx + 1) % len(palette_keys)
                    anim.palette = PALETTES[palette_keys[anim.p_idx]]
                elif event.key == pygame.K_v:  # Toggle view
                    anim.target_view = 0.0 if anim.target_view > 0.5 else 1.0
                elif event.key == pygame.K_t:  # Toggle day/night
                    anim.moon_mode = not anim.moon_mode
                elif event.key == pygame.K_r:  # Toggle auto-rotate
                    anim.auto_rotate = not anim.auto_rotate

        anim.update(dt)

        # Render
        anim.draw_backdrop(screen)
        anim.draw_particles(screen)

        # Center location of rose
        cx = WIDTH * 0.5
        # Move flower slightly up if Top-Down view
        cy = lerp(HEIGHT * 0.48, HEIGHT * 0.42, 1.0 - anim.current_view)

        # Gentle sway in wind
        sway = math.sin(anim.t * 1.25) * 14.0 * anim.current_view

        # Stem & leaves
        anim.draw_leaves_and_stem(screen, cx + sway, cy, anim.current_view, sway)

        # 3D Rose Flower
        anim.render_3d_rose(screen, cx + sway, cy)

        # UI Controls
        anim.draw_ui(screen)

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()