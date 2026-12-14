from io import BytesIO
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import logging

logging.getLogger("matplotlib.font_manager").setLevel(logging.CRITICAL)

def LatexBuffer(latex, fontsize=20, color="#8be9fd", dpi=200):
        try:
            line_height = fontsize / 72 * 1.5
            fig, ax = plt.subplots(
                figsize=(6, max(0.5, len(latex) * line_height))
            )

            ax.axis("off")
            
            fig.patch.set_alpha(0.0)

            for i, line in enumerate(latex):
                if not line: continue
                ax.text(
                    0.25,
                    1 - ((i + 0.5) / len(latex)),
                    f"${line}$",
                    fontsize=fontsize,
                    color=color,
                    usetex=False,
                    transform=ax.transAxes,
                    va="center"
                )

            buffer = BytesIO()
            fig.savefig(buffer,
                            format="png", 
                            dpi=dpi,
                            bbox_inches='tight',
                            pad_inches=0,
                            transparent=True)

            plt.close(fig)

            return buffer

        except:
             return BytesIO()