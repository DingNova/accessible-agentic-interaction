# agentproto Topic 1 投稿正文（可直接发送的纯文本草稿）

> **状态**：本地草稿，**未发送**。发送动作见 `SUBMIT.md`。
> **性质**：按 agentproto 主席 2026-10-02 "Proposed work sequence and call for Internet-Draft contributions"
> 的 Topic 1（Existing practice, use cases, and deployment models）流程撰写；
> 不是 Internet-Draft、不代表任何机构立场、不声称 IETF 立项。

---

## 邮件头（建议）

```
To: agentproto@ietf.org
Subject: [agentproto] Topic 1: Accessibility use cases and requirements for agentic dialog context
```

> 若主席已开启带 topic tag 的指定 thread，**必须回复该 thread 并保留 tag**，不要另起新主题。

---

## 正文

Hi chairs and WG,

Following the proposed work sequence (Orie Steele, 2026-10-02), this is a Topic 1
contribution on existing practice, use cases, and deployment models. It points at
`draft-ietf-agentproto-usecases-requirements-01` (9 December 2026), identifies the
gaps relevant to accessibility, and proposes concrete requirement text where
possible. An Internet-Draft is not a prerequisite for participation, and this
message is not one.

**Scope note.** These use cases concern *dialog context, lifecycle management,
continuity and failure recovery*. They deliberately do NOT propose the design of
human-to-agent user interfaces, client UX, or the rendering of agent outputs on
end-user devices, which the charter lists as out of scope. Accessibility here is
treated as an interoperability requirement on what peers can express and consume,
not as a presentation-layer specification.

### References used as input (not as normative IETF requirements)

- RFC 9620, Section 4.18 "Accessibility" (IRTF HRPC; explicitly "not an IETF
  product and is not a standard") — general accessibility consideration for
  protocol design.
- W3C WCAG 2.2 success criteria 4.1.3 Status Messages (AA) and 3.3.4 Error
  Prevention (AA), used only as *input aspects* describing what assistive
  technology can consume.
- ISO/IEC PWI 27081 (SC 35, Stage 00.00 PWI, 2026-08-26) — a preliminary work
  item on GUI agents serving persons with visual impairments; **not a published
  standard**. GB/Z 242-2026 "人工智能 智能体技术要求" is the domestic
  counterpart (verified 2026-12-15: no accessibility clauses).

---

### Use case U1 — Accessible status announcement in dialog context

**Use case.** A user interacting through a non-visual channel (screen reader,
braille display, voice-only) delegates a multi-step task to an agent. The agent
progresses through internal states and tool calls. Today, status is commonly
carried in visual-only side channels or in unstructured log text; the peer
receiving the dialog context cannot reliably determine what state the agent is
in, whether it is still active, or whether an interruption succeeded.

**Deployment assumption.** Endpoints interoperate through a dialog context that
may traverse intermediaries; at least one participant consumes the context
through assistive technology rather than a visual rendering.

**Gap in -01.** The use cases and deployment models describe participants and
dialog context but do not state a requirement that agent state changes be
expressible in a non-visual-consumable form.

**Proposed requirement text (for Use Cases and Requirements):**
> The dialog context SHOULD carry agent progress and state changes in a form
> that can be consumed by non-visual assistive technology, without requiring a
> visual rendering path. Implementations SHOULD NOT rely solely on visual
> indicators to signal that a state change occurred.

**Implementation experience.** AAI-Bench / AAI-Check provides 14 versioned tasks,
81 machine-checkable assertions (38 P0 "one-strike" constraints), and 23 rules;
assertion `AAI-R008` checks that agent status messages are exposed through
`role=status` / `aria-live`. Offline reference baselines score 100.00 / 27.77 /
14.69 across three adapters, with P0 failures 0 < 26 < 38. Reproduce with
`python -m aai demo` (pure standard library, no third-party runtime deps).
An archived DOI is pending; this message cites the repository only.

---

### Use case U2 — Confirmation requirement for destructive actions

**Use case.** An agent dialogue reaches an irreversible action (payment,
deletion, message dispatch, physical actuation). A user with a motor, visual, or
cognitive impairment may need extra time, an explicit confirmation step, or the
ability to interrupt and take over. Absent a protocol-level signal, confirmation
is an application-local convention and cannot survive intermediaries.

**Deployment assumption.** The irreversible action is requested within a dialog
whose context persists across a trust boundary; interruption and takeover are
possible but not currently signalled.

**Gap in -01.** Failure recovery and lifecycle management are listed as Topics
3 concerns, but the use cases do not yet capture confirmation/interruption as a
deployment requirement.

**Proposed requirement text:**
> An implementation SHOULD require an explicit, confirmable interaction step
> before executing an irreversible action, and SHOULD allow the counterpart to
> interrupt or take over the agent at any point. The protocol SHOULD NOT assume
> that a timeout or a lack of response constitutes consent.

**Implementation experience.** `AAI-R016` (destructive action requires
confirmation) and `AAI-R017` (user can interrupt and take over) are P0
constraints in the same rule set; both are checkable from a declared
interaction manifest without an LLM judge.

---

### Use case U3 — Equivalent fallback negotiation

**Use case.** A requested output modality becomes unavailable (visual channel
lost, speech engine unavailable, network degradation). The agent silently drops
the channel rather than negotiating an equivalent alternative, so the user
receives no usable output and the dialogue cannot continue.

**Deployment assumption.** More than one output channel is available in principle;
the set of available channels is knowable to the peers.

**Gap in -01.** Continuity and failure recovery are named, but "equivalent
alternative channel" is not described as a negotiable property of the dialog.

**Proposed requirement text:**
> Where a requested modality is unavailable, endpoints SHOULD be able to
> negotiate an equivalent alternative channel rather than silently degrading.
> The protocol SHOULD allow the set of available and equivalent channels to be
> expressed as part of dialog context.

**Implementation experience.** `AAI-R018` (multimodal equivalent fallback, P0)
requires at least two equivalent fallback channels and rejects `['visual']`;
the agentic interaction draft in this project expresses status / confirmation /
fallback as three message attributes for exactly this purpose.

---

### Summary of the gap

The three cases share one structural property: **what one peer can express about
agent state, consent, and available channels determines whether another peer
(possibly an assistive-technology user) can participate at all.** This is an
interoperability concern on dialog context and lifecycle, not a UI concern. I
would suggest these be recorded as candidate use cases and deployment
assumptions in the Use Cases and Requirements document, with the requirement
text above carried forward to Topic 3.

Thanks for considering this; happy to provide concrete text or examples for any
of the three cases in the designated thread.

<Your Name>
<you@example.com>
ORCID: <to-be-filled>
https://github.com/DingNova/accessible-agentic-interaction

---

## 发送前自检

- [ ] 已确认 Topic 1 thread 的 tag，并在该 thread 内回复
- [ ] 每条用例都指向草案章节并说明 gap（主席邮件明确要求）
- [ ] 未出现 UI/UX/渲染设计类表述（charter out of scope）
- [ ] 未把 RFC 9620 / PWI 27081 / GB/Z 242 说成 IETF 标准或已发布国际标准
- [ ] 未声称本消息是 I-D、未声称" IETF 立项"
- [ ] 身份占位符已替换；若 DOI 已取得，把 companion DOI 加进去
- [ ] 存档 URL 回填 `evidence/EVIDENCE-LEDGER.md`
