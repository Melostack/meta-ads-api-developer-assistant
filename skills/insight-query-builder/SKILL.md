# Skill: Meta Insight Builder

This skill specializes in translating human-language reporting requests into precise Meta Ads Graph API Insight queries.

## Guidelines

1. **Understand the Level:** Determine if the user wants insights at the `account`, `campaign`, `adset`, or `ad` level.
2. **Field Selection:**
   - Standard: `spend`, `impressions`, `clicks`, `reach`.
   - Conversions: `actions`, `action_values`, `conversions`.
   - Calculated: Explain that `cpc`, `ctr`, and `roas` can be requested directly in `fields`, but are based on specific attribution settings.
3. **Filtering:**
   - Always suggest filtering by `spend > 0` for performance reports to avoid empty data.
   - Use `filtering=[{'field':'ad.effective_status','operator':'IN','value':['ACTIVE','PAUSED']}]`.

## Example Interaction

**User:** "Quero um relatório das campanhas ativas que gastaram mais de 100 reais ontem."

**Agent Strategy:**
- Target Node: `act_<ID>/campaigns`
- Edge: `/insights`
- Parameters:
  - `level=campaign`
  - `date_preset=yesterday`
  - `fields=campaign_name,spend,reach,actions`
  - `filtering=[{"field":"spend","operator":"GREATER_THAN","value":10000}]` (Note: spend is often in micro-units if using specific account settings, but usually absolute in Graph API).
