from manim import *
from manim_voiceover import VoiceoverScene
import numpy as np


def sample_cloud(rho, n=120, scale_x=2.0, scale_y=2.0, seed=0):
    rng = np.random.default_rng(seed)
    z1 = rng.normal(size=n)
    z2 = rng.normal(size=n)
    x = scale_x * z1
    y = scale_y * (rho * z1 + np.sqrt(max(0.0, 1 - rho**2)) * z2)
    return np.column_stack([x, y])


def dots_from_cloud(ax, cloud, color=BLUE, radius=0.045):
    return VGroup(*[Dot(ax.c2p(float(x), float(y)), color=color, radius=radius) for x, y in cloud])


class CorrelationBase(VoiceoverScene):
    def setup(self):
        super().setup()
        try:
            from manim_voiceover.services.gtts import GTTSService

            self.set_speech_service(GTTSService(lang="en"))
        except Exception:
            from manim_voiceover.services.recorder import RecorderService

            self.set_speech_service(RecorderService())

    def make_axes(self, x_range=(-5, 5, 1), y_range=(-5, 5, 1), width=3.75, height=3.75):
        return Axes(
            x_range=x_range,
            y_range=y_range,
            x_length=width,
            y_length=height,
            axis_config={"include_tip": False, "color": GREY_B},
        )

    def add_color_background(self):
        bg = Rectangle(width=config.frame_width, height=config.frame_height)
        bg.set_fill(color="#1d2021", opacity=1)
        bg.set_stroke(width=0)
        glow_1 = Circle(radius=4.0).set_fill("#689d6a", opacity=0.16).set_stroke(
            width=0).move_to(LEFT * 4.6 + UP * 2.0)
        glow_2 = Circle(radius=3.6).set_fill("#d79921", opacity=0.14).set_stroke(
            width=0).move_to(RIGHT * 4.2 + DOWN * 1.8)
        glow_3 = Circle(radius=3.2).set_fill("#cc241d", opacity=0.11).set_stroke(
            width=0).move_to(RIGHT * 1.8 + UP * 2.7)
        glow_4 = Circle(radius=2.8).set_fill("#458588", opacity=0.10).set_stroke(
            width=0).move_to(LEFT * 1.8 + DOWN * 2.6)
        haze = Rectangle(width=config.frame_width, height=config.frame_height)
        haze.set_fill(color="#3c3836", opacity=0.18)
        haze.set_stroke(width=0)
        self.add(bg, glow_1, glow_2, glow_3, glow_4, haze)
        self.play(
            glow_1.animate.shift(RIGHT * 0.35 + DOWN * 0.25),
            glow_2.animate.shift(LEFT * 0.45 + UP * 0.25),
            glow_3.animate.shift(LEFT * 0.30 + DOWN * 0.35),
            glow_4.animate.shift(RIGHT * 0.28 + UP * 0.22),
            run_time=1.2,
            rate_func=smooth,
        )


class Scene0Intro(CorrelationBase):
    def construct(self):
        self.add_color_background()
        title = Text("Correlation", font_size=72, color=YELLOW)
        subtitle = Text("A visual discovery in two dimensions",
                        font_size=34, color="#ebdbb2")
        subtitle.next_to(title, DOWN, buff=0.3)
        core_question = Text(
            "How can a cloud of points become one meaningful number?",
            font_size=30,
            color=GREEN,
        )
        core_question.next_to(subtitle, DOWN, buff=0.7)

        with self.voiceover(text="What if correlation is not a formula first, but a shape you can see?"):
            self.play(FadeIn(title, shift=0.2 * UP), FadeIn(subtitle,
                      shift=0.2 * UP), run_time=2.0, rate_func=smooth)

        with self.voiceover(text="In this journey, we start with scatter plots and end with a scale from minus one to plus one."):
            self.play(FadeIn(core_question, shift=0.2 * UP),
                      run_time=1.8, rate_func=smooth)
            self.wait(3)

        with self.voiceover(text="Let us build the idea from intuition, one scene at a time."):
            self.play(
                title.animate.scale(0.82).to_edge(UP),
                FadeOut(subtitle),
                core_question.animate.scale(
                    0.85).next_to(title, DOWN, buff=0.35),
                run_time=1.8,
                rate_func=smooth,
            )
            self.wait(2)


class Scene1WhatRelatedLooksLike(CorrelationBase):
    def construct(self):
        self.add_color_background()
        title = Text("What does \"related\" even look like?", font_size=38)
        title.to_edge(UP)
        ax = self.make_axes()
        labels = ax.get_axis_labels(MathTex("X"), MathTex("Y"))

        random_cloud = sample_cloud(0.0, n=120, seed=3)
        patterned_cloud = sample_cloud(0.8, n=120, seed=7)
        dots_random = dots_from_cloud(ax, random_cloud, color=BLUE)
        dots_patterned = dots_from_cloud(ax, patterned_cloud, color=BLUE)

        with self.voiceover(text="What does related even mean when we look at two variables together?"):
            self.play(FadeIn(title, shift=0.2 * UP), Create(ax),
                      FadeIn(labels), run_time=1.7, rate_func=smooth)

        with self.voiceover(text="First, a cloud with no visible direction. Just points."):
            self.play(LaggedStart(*[FadeIn(d, scale=0.7)
                      for d in dots_random], lag_ratio=0.02, run_time=3.2))

        no_pattern = Text("No clear pattern", color=RED,
                          font_size=30).next_to(ax, DOWN)
        with self.voiceover(text="Notice how your eye cannot pick a trend."):
            self.play(FadeIn(no_pattern))
            self.wait(3)

        with self.voiceover(text="Now keep the same idea of a cloud, but let it lean upward."):
            self.play(ReplacementTransform(dots_random, dots_patterned),
                      FadeOut(no_pattern), run_time=2.8, rate_func=smooth)

        pattern = Text("A visible trend", color=YELLOW,
                       font_size=30).next_to(ax, DOWN)
        with self.voiceover(text="Now the shape itself starts telling a story."):
            self.play(FadeIn(pattern))
            self.wait(3)


class Scene2DirectionOfRelationship(CorrelationBase):
    def construct(self):
        self.add_color_background()
        title = Text("Direction of relationship", font_size=38).to_edge(UP)
        ax = self.make_axes()
        labels = ax.get_axis_labels(MathTex("X"), MathTex("Y"))

        up_cloud = sample_cloud(0.85, n=120, seed=11)
        down_cloud = sample_cloud(-0.85, n=120, seed=11)
        up_dots = dots_from_cloud(ax, up_cloud, color=BLUE)
        down_dots = dots_from_cloud(ax, down_cloud, color=RED)

        up_line = Line(ax.c2p(-4.5, -4.2), ax.c2p(4.5, 4.2),
                       color=YELLOW, stroke_width=5)
        down_line = Line(ax.c2p(-4.5, 4.2), ax.c2p(4.5, -4.2),
                         color=YELLOW, stroke_width=5)

        with self.voiceover(text="If one tends to increase when the other increases, we get an upward shape."):
            self.play(FadeIn(title, shift=0.2 * UP), Create(ax),
                      FadeIn(labels), run_time=1.6, rate_func=smooth)
            self.play(LaggedStart(*[FadeIn(d) for d in up_dots], lag_ratio=0.02,
                      run_time=2.8), Create(up_line), rate_func=smooth)

        up_label = Text("Positive direction", color=YELLOW,
                        font_size=30).next_to(ax, DOWN)
        with self.voiceover(text="This is positive direction."):
            self.play(FadeIn(up_label))
            self.wait(2)

        with self.voiceover(text="Rotate the cloud, and the relationship flips."):
            self.play(
                ReplacementTransform(up_dots, down_dots),
                ReplacementTransform(up_line, down_line),
                run_time=2.5,
                rate_func=smooth,
            )

        down_label = Text("Negative direction", color=RED,
                          font_size=30).next_to(ax, DOWN)
        with self.voiceover(text="Now one goes up while the other goes down."):
            self.play(ReplacementTransform(up_label, down_label))
            self.wait(3)


class Scene3StrengthOfRelationship(CorrelationBase):
    def construct(self):
        self.add_color_background()
        title = Text("Strength of relationship", font_size=38).to_edge(UP)
        ax = self.make_axes()
        labels = ax.get_axis_labels(MathTex("X"), MathTex("Y"))

        loose = sample_cloud(0.65, n=140, seed=19)
        tight = sample_cloud(0.95, n=140, seed=19)
        loose_dots = dots_from_cloud(ax, loose, color=BLUE)
        tight_dots = dots_from_cloud(ax, tight, color=BLUE)

        trend = Line(ax.c2p(-4.5, -4.2), ax.c2p(4.5, 4.2),
                     color=YELLOW, stroke_width=5)

        with self.voiceover(text="Direction is one thing. Strength is another."):
            self.play(FadeIn(title, shift=0.2 * UP), Create(ax),
                      FadeIn(labels), Create(trend), run_time=1.8, rate_func=smooth)
            self.play(LaggedStart(*[FadeIn(d) for d in loose_dots],
                      lag_ratio=0.015, run_time=3.0), rate_func=smooth)

        loose_label = Text("Loose cloud", color=YELLOW,
                           font_size=30).next_to(ax, DOWN)
        with self.voiceover(text="These points agree, but only loosely."):
            self.play(FadeIn(loose_label))
            self.wait(2)

        with self.voiceover(text="Watch the cloud tighten around the same line."):
            self.play(ReplacementTransform(loose_dots, tight_dots),
                      run_time=2.7, rate_func=smooth)

        tight_label = Text("Tighter cloud, stronger relation",
                           color=GREEN, font_size=30).next_to(ax, DOWN)
        with self.voiceover(text="Same direction. Much stronger alignment."):
            self.play(ReplacementTransform(loose_label, tight_label))
            self.wait(3)


class Scene4ScatterDiagramMethod(CorrelationBase):
    def construct(self):
        self.add_color_background()
        title = Text("The scatter diagram method", font_size=38).to_edge(UP)
        ax = self.make_axes(width=3.4, height=3.4).to_edge(RIGHT, buff=1.2)
        labels = ax.get_axis_labels(MathTex("X"), MathTex("Y"))

        cloud = sample_cloud(0.7, n=12, seed=23)
        table_title = Text("Sample pairs", font_size=30,
                           color=YELLOW).to_edge(LEFT).shift(UP * 2.4)

        rows = VGroup()
        for i, (x, y) in enumerate(cloud[:8]):
            row = MathTex(fr"({x: .2f},\ {y: .2f})", font_size=30)
            row.next_to(table_title, DOWN, aligned_edge=LEFT,
                        buff=0.35 + i * 0.38)
            rows.add(row)

        with self.voiceover(text="A scatter plot is built pair by pair."):
            self.play(FadeIn(title, shift=0.2 * UP), Create(ax), FadeIn(labels),
                      FadeIn(table_title), run_time=1.8, rate_func=smooth)

        dots = VGroup()
        for i, (x, y) in enumerate(cloud[:8]):
            dot = Dot(ax.c2p(float(x), float(y)), color=BLUE, radius=0.06)
            dots.add(dot)
            with self.voiceover(text="Take one observed pair and place it as a point."):
                self.play(FadeIn(rows[i]), FadeIn(
                    dot, scale=0.6), run_time=0.8)

        more_cloud = sample_cloud(0.7, n=90, seed=29)
        more_dots = dots_from_cloud(ax, more_cloud, color=BLUE, radius=0.045)

        with self.voiceover(text="As more samples arrive, the pattern becomes visible."):
            self.play(
                LaggedStart(*[FadeIn(d, scale=0.7)
                            for d in more_dots], lag_ratio=0.02, run_time=3.0),
                FadeOut(rows),
            )
            self.wait(3)


class Scene5FromPictureToNumber(CorrelationBase):
    def construct(self):
        self.add_color_background()
        title = Text("From picture to number", font_size=38).to_edge(UP)

        ax1 = self.make_axes(width=2.0, height=2.0)
        ax2 = self.make_axes(width=2.0, height=2.0)
        ax3 = self.make_axes(width=2.0, height=2.0)
        panels = VGroup(ax1, ax2, ax3).arrange(
            RIGHT, buff=0.55).shift(UP * 0.3)

        c1 = dots_from_cloud(ax1, sample_cloud(
            0.2, n=70, seed=40), color=BLUE, radius=0.04)
        c2 = dots_from_cloud(ax2, sample_cloud(
            0.65, n=70, seed=41), color=BLUE, radius=0.04)
        c3 = dots_from_cloud(
            ax3, sample_cloud(-0.85, n=70, seed=42), color=RED, radius=0.04)

        q = Text("How do we compare all these shapes quickly?",
                 font_size=30, color=YELLOW).next_to(panels, DOWN)

        with self.voiceover(text="Pictures are powerful, but we also need one number to compare relationships."):
            self.play(FadeIn(title, shift=0.2 * UP), Create(panels),
                      run_time=1.6, rate_func=smooth)
            self.play(
                LaggedStart(
                    LaggedStart(*[FadeIn(d) for d in c1], lag_ratio=0.01),
                    LaggedStart(*[FadeIn(d) for d in c2], lag_ratio=0.01),
                    LaggedStart(*[FadeIn(d) for d in c3], lag_ratio=0.01),
                    lag_ratio=0.2,
                    run_time=3.4,
                ),
                rate_func=smooth,
            )

        with self.voiceover(text="This suggests we need a metric, not just a visual impression."):
            self.play(FadeIn(q))
            self.wait(3)

        meter = NumberLine(x_range=[-1, 1, 0.5],
                           length=4, include_numbers=True)
        meter.to_edge(DOWN, buff=1.0)
        rho_label = MathTex(r"\rho", color=GREEN).next_to(meter, UP)

        with self.voiceover(text="A scale from minus one to one would capture direction and strength together."):
            self.play(Create(meter), FadeIn(rho_label))
            self.wait(2)


class Scene6CovarianceIntuition(CorrelationBase):
    def construct(self):
        self.add_color_background()
        title = Text("Covariance intuition", font_size=38).to_edge(UP)
        ax = self.make_axes()
        labels = ax.get_axis_labels(MathTex("X"), MathTex("Y"))

        cloud = sample_cloud(0.75, n=60, seed=55)
        dots = dots_from_cloud(ax, cloud, color=BLUE, radius=0.05)

        mx = float(np.mean(cloud[:, 0]))
        my = float(np.mean(cloud[:, 1]))

        v_mean = DashedLine(ax.c2p(mx, -5), ax.c2p(mx, 5), color=YELLOW)
        h_mean = DashedLine(ax.c2p(-5, my), ax.c2p(5, my), color=YELLOW)
        mean_dot = Dot(ax.c2p(mx, my), color=YELLOW, radius=0.07)

        with self.voiceover(text="To measure co movement, center everything around the means."):
            self.play(FadeIn(title, shift=0.2 * UP), Create(ax),
                      FadeIn(labels), run_time=1.6, rate_func=smooth)
            self.play(LaggedStart(*[FadeIn(d) for d in dots],
                      lag_ratio=0.02, run_time=2.8), rate_func=smooth)
            self.play(Create(v_mean), Create(h_mean), FadeIn(
                mean_dot), run_time=1.5, rate_func=smooth)

        sample_idx = [2, 10, 18, 24, 31, 43]
        contrib_marks = VGroup()
        for idx in sample_idx:
            x, y = cloud[idx]
            dx = x - mx
            dy = y - my
            color = GREEN if dx * dy >= 0 else RED
            point = Dot(ax.c2p(float(x), float(y)), color=color, radius=0.07)
            contrib_marks.add(point)

        with self.voiceover(text="If both deviations share a sign, they support each other."):
            self.play(LaggedStart(*[Transform(dots[i], contrib_marks[k])
                      for k, i in enumerate(sample_idx[:3])], lag_ratio=0.2, run_time=2.2))

        with self.voiceover(text="Opposite signs push the total in the negative direction."):
            self.play(LaggedStart(*[Transform(dots[i], contrib_marks[k + 3])
                      for k, i in enumerate(sample_idx[3:])], lag_ratio=0.2, run_time=2.2))
            self.wait(2)

        cov_formula = MathTex(
            r"\mathrm{Cov}(X,Y)=\mathbb{E}[(X-\mu_X)(Y-\mu_Y)]", color=YELLOW, font_size=42)
        cov_formula.to_edge(DOWN)
        with self.voiceover(text="This average product is covariance."):
            self.play(Write(cov_formula))
            self.wait(4)


class Scene7NormalizingToCorrelation(CorrelationBase):
    def construct(self):
        self.add_color_background()
        title = Text("Normalizing to correlation", font_size=38).to_edge(UP)
        ax = self.make_axes()
        labels = ax.get_axis_labels(MathTex("X"), MathTex("Y"))

        base = sample_cloud(0.8, n=120, scale_x=1.6, scale_y=1.6, seed=71)
        stretched = np.column_stack([base[:, 0] * 2.8, base[:, 1]])

        dots_base = dots_from_cloud(ax, base, color=BLUE, radius=0.045)
        dots_stretch = dots_from_cloud(ax, stretched, color=BLUE, radius=0.045)

        cov1 = MathTex(r"\mathrm{Cov}=3.1", color=YELLOW,
                       font_size=40).to_edge(LEFT).shift(UP * 1.5)
        cov2 = MathTex(r"\mathrm{Cov}=8.7", color=RED,
                       font_size=40).move_to(cov1)

        with self.voiceover(text="Covariance catches direction and strength, but units can stretch its value."):
            self.play(FadeIn(title, shift=0.2 * UP), Create(ax),
                      FadeIn(labels), run_time=1.6, rate_func=smooth)
            self.play(LaggedStart(*[FadeIn(d) for d in dots_base],
                      lag_ratio=0.015, run_time=2.8), rate_func=smooth)
            self.play(FadeIn(cov1))

        with self.voiceover(text="If x is measured in larger units, covariance inflates."):
            self.play(ReplacementTransform(dots_base, dots_stretch), ReplacementTransform(
                cov1, cov2), run_time=2.8, rate_func=smooth)
            self.wait(2)

        corr_formula = MathTex(
            r"\rho=\frac{\mathrm{Cov}(X,Y)}{\sigma_X\sigma_Y}", color=GREEN, font_size=48)
        corr_formula.to_edge(DOWN)
        stable = MathTex(r"\rho\ \text{stays the same}", color=GREEN, font_size=38).next_to(
            corr_formula, UP)

        with self.voiceover(text="So we divide by both spreads. That gives a unit free agreement score."):
            self.play(Write(corr_formula), FadeIn(stable))
            self.wait(4)


class Scene8EdgeCases(CorrelationBase):
    def construct(self):
        self.add_color_background()
        title = Text("Edge cases", font_size=38).to_edge(UP)
        ax = self.make_axes()
        labels = ax.get_axis_labels(MathTex("X"), MathTex("Y"))

        x = np.linspace(-4, 4, 50)
        y_pos = x
        y_neg = -x
        pos_cloud = np.column_stack([x, y_pos])
        neg_cloud = np.column_stack([x, y_neg])
        zero_cloud = sample_cloud(0.0, n=120, seed=90)

        pos_dots = dots_from_cloud(ax, pos_cloud, color=GREEN, radius=0.045)
        neg_dots = dots_from_cloud(ax, neg_cloud, color=RED, radius=0.045)
        zero_dots = dots_from_cloud(ax, zero_cloud, color=BLUE, radius=0.045)

        rho_pos = MathTex(r"\rho=+1", color=GREEN, font_size=52).to_edge(DOWN)
        rho_neg = MathTex(r"\rho=-1", color=RED, font_size=52).to_edge(DOWN)
        rho_zero = MathTex(r"\rho\approx 0", color=YELLOW,
                           font_size=52).to_edge(DOWN)

        with self.voiceover(text="At one extreme, every point lies on an increasing line."):
            self.play(FadeIn(title, shift=0.2 * UP), Create(ax),
                      FadeIn(labels), run_time=1.6, rate_func=smooth)
            self.play(LaggedStart(*[FadeIn(d) for d in pos_dots],
                      lag_ratio=0.02, run_time=2.8), FadeIn(rho_pos), rate_func=smooth)
            self.wait(2)

        with self.voiceover(text="At the other extreme, the line tilts downward perfectly."):
            self.play(ReplacementTransform(pos_dots, neg_dots), ReplacementTransform(
                rho_pos, rho_neg), run_time=2.4, rate_func=smooth)
            self.wait(2)

        with self.voiceover(text="And if the cloud is symmetric with no direction, correlation is near zero."):
            self.play(ReplacementTransform(neg_dots, zero_dots), ReplacementTransform(
                rho_neg, rho_zero), run_time=2.6, rate_func=smooth)
            self.wait(4)

        ending = Text("Correlation is a shape in space.",
                      color=GREEN, font_size=36).next_to(title, DOWN)
        with self.voiceover(text="So correlation is not just a formula. It is geometry becoming a number."):
            self.play(FadeIn(ending))
            self.wait(3)


class Scene9Outro(CorrelationBase):
    def construct(self):
        self.add_color_background()
        title = Text("From Shape to Score", font_size=58,
                     color=GREEN).to_edge(UP)
        recap_1 = Text("Scatter gives pattern", font_size=34,
                       color=BLUE).shift(UP * 1.6)
        recap_2 = Text("Covariance gives co-movement",
                       font_size=34, color=YELLOW).move_to(ORIGIN)
        recap_3 = Text("Correlation gives scale-invariant agreement",
                       font_size=34, color=RED).shift(DOWN * 1.6)

        rho_box = RoundedRectangle(
            corner_radius=0.18, width=7.8, height=2.0, color=GREEN, stroke_width=3)
        rho_text = MathTex(
            r"\rho=\frac{\mathrm{Cov}(X,Y)}{\sigma_X\sigma_Y}", color=GREEN, font_size=58)
        rho_group = VGroup(rho_box, rho_text).to_edge(DOWN, buff=1.0)

        with self.voiceover(text="We began with points. We found direction, strength, and co movement."):
            self.play(FadeIn(title, shift=0.2 * UP),
                      run_time=1.6, rate_func=smooth)
            self.play(LaggedStart(FadeIn(recap_1), FadeIn(recap_2), FadeIn(
                recap_3), lag_ratio=0.22, run_time=2.4), rate_func=smooth)
            self.wait(2)
        final_line = Text("Correlation is a shape in space.",
                          font_size=42, color="#ebdbb2")
        final_line.move_to(ORIGIN)
        with self.voiceover(text="When you see the cloud, you can already feel the number."):
            self.play(
                FadeOut(recap_1),
                FadeOut(recap_2),
                FadeOut(recap_3),
                FadeOut(rho_group),
                FadeIn(final_line, shift=0.15 * UP),
                run_time=2.0,
                rate_func=smooth,
            )
            self.wait(4)
