"use client";

import Link from "next/link";
import type { ReactNode } from "react";
import { useTranslation } from "@/lib/i18n/LanguageProvider";
import { localeHref } from "@/lib/i18n/urls";
import { RevealOnScroll } from "@/components/ui/RevealOnScroll";
import { NovelsSectionCover, RakibulismSectionCover, SeriesSectionCover, StoriesSectionCover } from "@/components/home/SectionCovers";

/**
 * The reading cards after the bio: /stories, /novels, /series and
 * /rakibulism, his philosophy, two by two. Each shows a cover for the whole
 * section, in the glass style of the project icons (see SectionCovers).
 */
export function ReadingCards() {
  const { dict, locale } = useTranslation();
  const t = dict.home.reading;
  const cards = [
    { key: "stories", href: "/stories", text: t.stories, art: <StoriesSectionCover /> },
    { key: "novels", href: "/novels", text: t.novels, art: <NovelsSectionCover /> },
    { key: "series", href: "/series", text: t.series, art: <SeriesSectionCover /> },
    { key: "rakibulism", href: "/rakibulism", text: dict.home.philosophy, art: <RakibulismSectionCover /> },
  ];
  return (
    <section id="reading" className="w-full scroll-mt-8">
      {/* The heading reveals with its cards, so it never shows alone above
          an empty space. */}
      <RevealOnScroll className="flex w-full flex-col items-start gap-4">
        <h2 className="text-[16px] leading-[1.4] tracking-[-0.32px] text-ink-muted">{t.label}</h2>
        <div className="grid w-full grid-cols-1 gap-4 sm:grid-cols-2">
          {cards.map((c) => (
            <Card key={c.key} href={localeHref(locale, c.href)} title={c.text.title} description={c.text.description}>
              {c.art}
            </Card>
          ))}
        </div>
      </RevealOnScroll>
    </section>
  );
}

/** A section card: the section's cover on top, then the title and one
 *  line. */
function Card({ href, title, description, children }: { href: string; title: string; description: string; children: ReactNode }) {
  return (
    <Link
      href={href}
      className={`group flex w-full flex-col overflow-hidden rounded-xl border border-line-strong bg-paper-raised transition-colors hover:border-line focus-visible:border-line`}
    >
      <span className="relative flex h-44 w-full items-center justify-center overflow-hidden border-b border-line-strong bg-paper-sunken text-ink-faint">
        <span aria-hidden className="contents">
          {children}
        </span>
      </span>
      <span className="flex flex-col items-start gap-1 p-4">
        <h3 className="text-[18px] font-medium leading-[1.3] text-ink">{title}</h3>
        <span className="text-[14px] leading-[1.4] text-ink-muted">{description}</span>
      </span>
    </Link>
  );
}
