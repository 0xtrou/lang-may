import * as React from "react";
import { Slot } from "radix-ui";
import { cva, type VariantProps } from "class-variance-authority";
import { cn } from "@/lib/utils";

const badgeVariants = cva("lm-badge", {
  variants: {
    variant: {
      default: "",
      primary: "lm-badge--primary",
      secondary: "lm-badge--secondary",
      success: "lm-badge--success",
      info: "lm-badge--info",
      accent: "lm-badge--accent",
      destructive: "lm-badge--destructive",
      outline: "lm-badge--outline",
    },
    bounce: { true: "lm-badge--bounce", false: "" },
  },
  defaultVariants: { variant: "default", bounce: false },
});

function Badge({
  className,
  variant,
  bounce,
  asChild = false,
  ...props
}: React.ComponentProps<"span"> & VariantProps<typeof badgeVariants> & { asChild?: boolean }) {
  const Comp = asChild ? Slot.Root : "span";
  return <Comp data-slot="badge" className={cn(badgeVariants({ variant, bounce }), className)} {...props} />;
}

export { Badge, badgeVariants };
