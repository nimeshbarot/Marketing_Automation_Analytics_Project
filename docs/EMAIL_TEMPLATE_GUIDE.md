# HTML email template guide

The six `.html` files in `email_templates/` are complete HTML documents. To preview their visual design, open them in Chrome or Edge. Opening them in VS Code shows the HTML source, which is expected.

## Included templates
- `welcome.html`
- `cart_recovery.html`
- `post_purchase.html`
- `winback.html`
- `ab_variant_a.html`
- `ab_variant_b.html`

## Personalization placeholders
- `{{ first_name }}` — recipient's first name.
- `{{ campaign_url }}` — destination URL; the template appends UTM parameters.
- `{{ unsubscribe_url }}` — unsubscribe endpoint supplied by an ESP.
- `{{ preferences_url }}` — preference-centre endpoint supplied by an ESP.

These are provider-neutral placeholders. They must be mapped to the syntax supported by a real email platform before sending. The project does not send email.

## QA considerations
The automated checks validate document structure, viewport metadata, responsive CSS, table-based email layout, unsubscribe placeholder, tracked CTA, balanced placeholders, no JavaScript and safe link placeholders. They do not prove that the template renders identically in all email clients. Before production use, test with a real ESP preview and inbox rendering service.
