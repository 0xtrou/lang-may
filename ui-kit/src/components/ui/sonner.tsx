import { Toaster as Sonner, type ToasterProps } from "sonner";
import { InfoGlyph, RainGlyph, RiceGlyph, CloseGlyph, SpinnerGlyph } from "./glyphs";

/** shadcn's Toaster, unstyled sonner + lm-toast skin. Warning uses the rain cue, never red (AB §4). */
function Toaster(props: ToasterProps) {
  return (
    <Sonner
      position="top-center"
      gap={10}
      toastOptions={{
        unstyled: true,
        classNames: {
          toast: "lm-toast",
          success: "lm-toast--success",
          warning: "lm-toast--warning",
          error: "lm-toast--error",
        },
      }}
      icons={{
        success: <RiceGlyph style={{ color: "var(--lm-color-lua-face)" }} />,
        info: <InfoGlyph style={{ color: "var(--lm-color-wood)" }} />,
        warning: <RainGlyph style={{ color: "var(--lm-color-mua)" }} />,
        error: <CloseGlyph style={{ color: "var(--lm-color-son)" }} />,
        loading: <SpinnerGlyph style={{ color: "var(--lm-color-wood)" }} />,
      }}
      {...props}
    />
  );
}

export { Toaster };
