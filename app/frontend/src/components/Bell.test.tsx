import { render, screen } from "@testing-library/react";
import Bell, { RED_BELL, YELLOW_BELL } from "@/components/Bell";

it.each([0, -1])("renders nothing at %i", (count) => {
  const { container } = render(<Bell kind="red" count={count} />);
  expect(container).toBeEmptyDOMElement();
});

it("names the red bell for cards with its count", () => {
  render(<Bell kind="red" count={3} />);
  const bell = screen.getByRole("img", { name: `${RED_BELL}: 3` });
  expect(bell).toHaveAttribute("title", RED_BELL);
  expect(bell).toHaveTextContent("3");
});

it("names the yellow bell for guide questions", () => {
  render(<Bell kind="yellow" count={1} />);
  expect(screen.getByRole("img", { name: `${YELLOW_BELL}: 1` })).toHaveAttribute("title", YELLOW_BELL);
});
