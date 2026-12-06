+++
title = "GetAbilityDescriptionHeader"
api_version = "101051"
category = "General"
+++

# GetAbilityDescriptionHeader

Retrieves the header text for an ability description based on the ability ID and caster.

## Signature

```lua
GetAbilityDescriptionHeader(abilityId, casterUnitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | Identifies the ability. |
| casterUnitTag | string | Identifies the caster of the ability. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| header | string | The header text for the ability description. |

## Example

```lua
local header = GetAbilityDescriptionHeader(12345, "player")
