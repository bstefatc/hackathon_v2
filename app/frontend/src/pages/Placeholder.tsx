import Crumbs from "@/components/Crumbs";
import { usePageTitle } from "@/lib/utils";

/** Stands in for a screen a later slice builds. Replace the route's element, then delete the use. */
export default function Placeholder({ title }: { title: string }) {
  usePageTitle(title);
  return (
    <div>
      <Crumbs items={[{ label: title }]} />
      <p className="text-muted-foreground">This screen is not built yet.</p>
    </div>
  );
}
