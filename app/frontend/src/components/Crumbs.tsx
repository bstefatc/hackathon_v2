import { Fragment } from "react";
import { Link } from "react-router-dom";

export interface Crumb {
  label: string;
  /** Only given when the role may open that screen. */
  to?: string;
}

/** The screen heading: `Halls › Electronics › Soldering`. The last crumb is the current screen. */
export default function Crumbs({ items }: { items: Crumb[] }) {
  return (
    <h1 className="mb-4 font-serif text-[17px] font-semibold text-brand sm:text-[30px]">
      {items.map((item, index) => (
        <Fragment key={index}>
          {index > 0 && <span aria-hidden="true"> › </span>}
          {item.to && index < items.length - 1 ? (
            <Link to={item.to} className="underline-offset-4 hover:underline">
              {item.label}
            </Link>
          ) : (
            <span>{item.label}</span>
          )}
        </Fragment>
      ))}
    </h1>
  );
}
