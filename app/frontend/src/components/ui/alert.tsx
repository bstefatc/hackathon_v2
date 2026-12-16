import { cva, type VariantProps } from "class-variance-authority";
import * as React from "react";
import { cn } from "@/lib/utils";

const alertVariants = cva("rounded-lg border px-4 py-3 text-base", {
  variants: {
    variant: {
      destructive: "border-destructive/40 bg-destructive-soft text-destructive",
      warning: "border-warning/40 bg-warning-soft text-warning",
      info: "border-secondary-foreground/20 bg-secondary text-secondary-foreground",
    },
  },
  defaultVariants: { variant: "info" },
});

export interface AlertProps extends React.HTMLAttributes<HTMLDivElement>, VariantProps<typeof alertVariants> {}

/** Errors are `role="alert"` (inline, under the form); every other note is `role="status"`. */
const Alert = React.forwardRef<HTMLDivElement, AlertProps>(({ className, variant, role, ...props }, ref) => (
  <div
    ref={ref}
    role={role ?? (variant === "destructive" ? "alert" : "status")}
    className={cn(alertVariants({ variant }), className)}
    {...props}
  />
));
Alert.displayName = "Alert";

export { Alert };
