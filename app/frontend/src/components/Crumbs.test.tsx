import { render, screen } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import { ROUTER_FUTURE } from "@/App";
import Crumbs from "@/components/Crumbs";

const renderCrumbs = (items: Parameters<typeof Crumbs>[0]["items"]) =>
  render(
    <MemoryRouter future={ROUTER_FUTURE}>
      <Crumbs items={items} />
    </MemoryRouter>,
  );

it("renders the trail as one heading with separators", () => {
  renderCrumbs([{ label: "Halls", to: "/halls" }, { label: "Electronics", to: "/halls/1" }, { label: "Soldering" }]);
  expect(screen.getByRole("heading", { level: 1 })).toHaveTextContent("Halls › Electronics › Soldering");
});

it("links earlier crumbs that have a route", () => {
  renderCrumbs([{ label: "Halls", to: "/halls" }, { label: "Electronics", to: "/halls/1" }, { label: "Soldering" }]);
  expect(screen.getByRole("link", { name: "Halls" })).toHaveAttribute("href", "/halls");
  expect(screen.getByRole("link", { name: "Electronics" })).toHaveAttribute("href", "/halls/1");
  expect(screen.queryByRole("link", { name: "Soldering" })).not.toBeInTheDocument();
});

it("leaves a crumb without a route as text", () => {
  renderCrumbs([{ label: "Halls" }, { label: "Electronics", to: "/halls/1" }, { label: "Soldering" }]);
  expect(screen.queryByRole("link", { name: "Halls" })).not.toBeInTheDocument();
  expect(screen.getByRole("link", { name: "Electronics" })).toBeInTheDocument();
});

it("never links the last crumb, even with a route", () => {
  renderCrumbs([{ label: "Halls", to: "/halls" }]);
  expect(screen.queryByRole("link")).not.toBeInTheDocument();
  expect(screen.getByRole("heading")).toHaveTextContent(/^Halls$/);
});
