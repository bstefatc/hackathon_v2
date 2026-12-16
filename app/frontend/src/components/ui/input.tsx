import * as React from "react";
import { cn } from "@/lib/utils";

const Input = React.forwardRef<HTMLInputElement, React.InputHTMLAttributes<HTMLInputElement>>(
  ({ className, type = "text", ...props }, ref) => (
    <input
      ref={ref}
      type={type}
      className={cn("min-h-[44px] w-full rounded-md border-2 border-input bg-card px-3 py-2 text-base", className)}
      {...props}
    />
  ),
);
Input.displayName = "Input";

export { Input };
