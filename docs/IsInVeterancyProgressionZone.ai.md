+++
title = "IsInVeterancyProgressionZone"
api_version = "101051"
category = "General"
+++

# IsInVeterancyProgressionZone

Checks if the player is currently in a zone designated for veterancy progression.

## Signature

```lua
IsInVeterancyProgressionZone()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isInVeterancyZone | bool | True if the player is in a veterancy progression zone, false otherwise. |

## Example

```lua
if IsInVeterancyProgressionZone() then
    -- Logic to handle veterancy progression
end
