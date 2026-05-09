import './globals.css';
import Link from 'next/link';
import type { ReactNode } from 'react';

export const metadata = { title: 'AstraMLOps', description: 'Production AI lifecycle platform' };

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en">
      <body>
        <nav className="nav">
          <div className="nav-inner">
            <Link className="brand" href="/dashboard">AstraMLOps</Link>
            <div className="nav-links">
              <Link href="/dashboard">Dashboard</Link>
              <Link href="/lifecycle">Lifecycle</Link>
              <Link href="/experiments">Experiments</Link>
              <Link href="/registry">Registry</Link>
              <Link href="/monitoring">Monitoring</Link>
              <Link href="/drift">Drift</Link>
              <Link href="/deployments">Deployments</Link>
              <Link href="/evidence">Evidence</Link>
            </div>
          </div>
        </nav>
        {children}
      </body>
    </html>
  );
}
