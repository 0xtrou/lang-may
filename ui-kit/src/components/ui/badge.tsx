import * as React from "react";
import { Slot } from "radix-ui";
import { cva, type VariantProps } from "class-variance-authority";
import { cn } from "@/lib/utils";

const badgeVariants = cva("lm-badge", {
  variants: {
    variant: {
      default: "",
      thoc: "",
      ngoi: "lm-badge--ngoi",
      lua: "lm-badge--lua",
      troi: "lm-badge--troi",
      mua: "lm-badge--mua",
      wood: "lm-badge--wood",
      outline: "lm-badge--outline",
    },
  },
  defaultVariants: { variant: "default" },
});

function Badge({
  className,
  variant,
  asChild = false,
  ...props
}: React.ComponentProps<"span"> & VariantProps<typeof badgeVariants> & { asChild?: boolean }) {
  const Comp = asChild ? Slot.Root : "span";
  return <Comp data-slot="badge" className={cn(badgeVariants({ variant }), className)} {...props} />;
}

export { Badge, badgeVariants };
