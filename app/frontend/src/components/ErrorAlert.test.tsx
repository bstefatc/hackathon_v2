import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import ErrorAlert from "@/components/ErrorAlert";

it("shows the message without a retry button", () => {
  render(<ErrorAlert message="Could not load." />);
  expect(screen.getByRole("alert")).toHaveTextContent("Could not load.");
  expect(screen.queryByRole("button")).not.toBeInTheDocument();
});

it("offers Try again and calls onRetry", async () => {
  const onRetry = vi.fn();
  render(<ErrorAlert message="Could not load." onRetry={onRetry} />);
  await userEvent.click(screen.getByRole("button", { name: "Try again" }));
  expect(onRetry).toHaveBeenCalledTimes(1);
});
