import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Utah Mortgage Lending Trends & Rate Dynamics Analysis",
  description:
    "Dashboard analisis tren pembiayaan hipotek dan dinamika suku bunga Utah periode 2018-2022.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="id" className="dark">
      <body className="bg-[#070B14] text-slate-100 antialiased selection:bg-sky-500/30 selection:text-sky-100">
        {children}
      </body>
    </html>
  );
}
