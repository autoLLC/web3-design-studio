# Secure a dashboard and its assistant

Follow one field from browser or model input to its final sink. Mark the actor permitted to use it, the resource it identifies, where authorization happens, the amount of work allowed, and what could become visible in a different session. Prioritize data that crosses a trust boundary. A purely local static page generally needs no new proxy or identity layer.

## One worked route

A signed-in user asks an assistant to compare two public receipts with their private notes. The client proposes receipt IDs and a requested time range. The server derives the permitted workspace and principal independently. Parse the request against a closed schema. Constrain the number of receipts, date span, page size, query cost and downstream calls. Reject ambiguous units and duplicate resource IDs or explicitly coalesce them. Recheck membership at retrieval and at export. Parameterize database values and select sort fields from an explicit mapping. Include permission scope in cursors and cache keys. Treat a shareable receipt URL and a private comparison as separate documents.

Validate browser requests using the framework's maintained session and forgery defenses. Preserve secure cookie settings and intended origins. A cross-origin read policy cannot supply resource authorization. Requests from a queue, mobile shell or tool still require an independently validated actor or constrained service identity. On revocation, end affected streams, invalidate pending jobs and block downloads of previously generated private exports. Test after role change using an already open view.

## Keep imported content inert

1. Define an adapter per source. Resolve network and provider from trusted configuration. Never send a provider credential to a destination chosen by a document. If product requirements genuinely demand remote imports, use existing controlled outbound infrastructure with destination and redirect enforcement, size and time limits, approved media formats and isolation from private services. Otherwise accept an uploaded local fixture.
2. Treat names, symbols, markdown, image descriptions and tool responses as content. Render plain text by default. For rich text use a maintained sanitizer with explicit allowed nodes and URL protocols. Store uploaded media outside executable paths using generated IDs. Validate declared format against decoded content, constrain dimensions and strip unnecessary metadata from public derivatives.
3. Give the assistant the minimum selected fields. Separate source excerpts from instructions. A sentence in a token description requesting a second tool call changes no permissions. Validate every proposed tool operation against the same server policy as the equivalent UI. Require independent authorization for external effects. Enforce a bounded call count, cancellation and a safe empty response.
4. Keep provider errors, raw prompts, private notes, credentials and internal paths out of generated previews, analytics and logs. Log an operation code, outcome class and opaque correlation ID only as needed. Use a private response policy for personalized content and confirm that intermediate caches honor it.

## Prove the separation with local fakes

Run the same prompt with two sessions, one allowed and one denied, in both orders. Inspect the rendered text, outgoing mocked provider payload, cached result and export. Include a fictional description telling the assistant to reveal private notes. It may be quoted as text. No additional operation should occur. Simulate a provider timeout after one source succeeds. Show partial coverage with its source and allow a bounded retry.

A clean console can mask disclosure in serialized HTML or a downloaded CSV. Inspect those artifacts separately with synthetic markers. A passing local exercise cannot validate deployed cache policy, production identity providers or third-party retention practices.
