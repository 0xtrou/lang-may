import * as React from "react";
import { Progress as ProgressPrimitive } from "radix-ui";
import { cn } from "@/lib/utils";

function Progress({
  className,
  value,
  tone = "thoc",
  size = "default",
  ...props
}: React.ComponentProps<typeof ProgressPrimitive.Root> & { tone?: "thoc" | "lua" | "ngoi"; size?: "default" | "sm" }) {
  return (
    <ProgressPrimitive.Root
      data-slot="progress"
      value={value}
      className={cn("lm-progress", tone !== "thoc" && `lm-progress--${tone}`, size === "sm" && "lm-progress--sm", className)}
      {...props}
    >
      <ProgressPrimitive.Indicator
        data-slot="progress-indicator"
        className="lm-progress__fill"
        style={{ transform: `translateX(-${100 - (value || 0)}%)` }}
      />
    </ProgressPrimitive.Root>
  );
}

export { Progress };
