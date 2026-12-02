import React from "react";
import { fireEvent, render, screen } from "@testing-library/react";
import { beforeEach, describe, expect, it, vi } from "vitest";
import Home from "./page";

describe("Grounded or Not page", () => {
  beforeEach(() => vi.restoreAllMocks());

  it("shows claim-level verdicts after a successful check", async () => {
    vi.stubGlobal("fetch", vi.fn().mockResolvedValue({ ok: true, json: async () => ({ results: [{ claim: "Refunds take 5 days.", verdict: "SUPPORTED", evidence: "Refunds take 5 days.", score: 0.94 }], coverage: 100, supported_claims: 1, unsupported_claims: 0, missing_facts: [] }) }));
    render(<Home />);
    fireEvent.change(screen.getByLabelText("Reference document"), { target: { value: "Refunds take 5 days." } });
    fireEvent.change(screen.getByLabelText("Answer to verify"), { target: { value: "Refunds take 5 days." } });
    fireEvent.click(screen.getByRole("button", { name: /check grounding/i }));
    expect(await screen.findByText("SUPPORTED")).toBeInTheDocument();
    expect(screen.getByText("Best matching evidence")).toBeInTheDocument();
  });
});

