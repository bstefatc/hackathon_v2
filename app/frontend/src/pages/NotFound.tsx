import { Link, Navigate } from "react-router-dom";
import Crumbs from "@/components/Crumbs";
import { canOpen } from "@/lib/roles";
import { useSession } from "@/lib/session";
import { usePageTitle } from "@/lib/utils";

export default function NotFound() {
  usePageTitle("Not found");
  const { me } = useSession();
  // A role with no Halls page has nothing to go back to: send it to its landing route (D-90).
  if (me && !canOpen(me, "halls")) return <Navigate to={me.landing} replace />;
  return (
    <div>
      <Crumbs items={[{ label: "Not found" }]} />
      <p>
        <Link to="/halls" className="font-semibold text-brand underline underline-offset-4">
          To the halls
        </Link>
      </p>
    </div>
  );
}
