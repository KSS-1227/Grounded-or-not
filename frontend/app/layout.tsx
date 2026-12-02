import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Grounded or Not — Answer verification",
  description: "Check AI answers against a source document with local semantic analysis.",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return <html lang="en"><body>{children}</body></html>;
}

