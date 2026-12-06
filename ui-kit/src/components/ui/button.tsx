import * as React from "react";
import { Slot } from "radix-ui";
import { cva, type VariantProps } from "class-variance-authority";
import { cn } from "@/lib/utils";

const buttonVariants = cva("lm-button", {
  variants: {
    variant: {
      default: "lm-button--primary",
      primary: "lm-button--primary",
      secondary: "lm-button--secondary",
      success: "lm-button--success",
      reward: "lm-button--reward",
      outline: "lm-button--outline",
      ghost: "lm-button--ghost",
      destructive: "lm-button--destructive",
    },
    size: {
      default: "",
      sm: "lm-button--sm",
      lg: "lm-button--lg",
      icon: "lm-button--icon",
      "icon-sm": "lm-button--icon lm-button--sm",
    },
  },
  defaultVariants: { variant: "primary", size: "default" },
});

type ButtonProps = React.ComponentProps<"button"> &
  VariantProps<typeof buttonVariants> & {
    asChild?: boolean;
    /** showcase only: force a visual state */
    demo?: "hover" | "active" | "focus";
  };

function Button({ className, variant, size, asChild = false, demo, ...props }: ButtonProps) {
  const Comp = asChild ? Slot.Root : "button";
  return (
    <Comp
      data-slot="button"
      data-demo={demo}
      className={cn(buttonVariants({ variant, size }), className)}
      {...props}
    />
  );
}

export { Button, buttonVariants };
