import { Toaster as Sonner, type ToasterProps } from "sonner";
import { InfoGlyph, RainGlyph, RiceGlyph, CloseGlyph, SpinnerGlyph } from "./glyphs";

/** shadcn Toaster: unstyled sonner wearing the lm-toast skin. Warnings use the rain glyph, never red. */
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
          info: "lm-toast--info",
          warning: "lm-toast--warning",
          error: "lm-toast--error",
        },
      }}
      icons={{
        success: <RiceGlyph style={{ color: "var(--lm-success)" }} />,
        info: <InfoGlyph style={{ color: "var(--lm-outline)" }} />,
        warning: <RainGlyph style={{ color: "var(--lm-info)" }} />,
        error: <CloseGlyph style={{ color: "var(--lm-danger)" }} />,
        loading: <SpinnerGlyph style={{ color: "var(--lm-outline)" }} />,
      }}
      {...props}
    />
  );
}

export { Toaster };
