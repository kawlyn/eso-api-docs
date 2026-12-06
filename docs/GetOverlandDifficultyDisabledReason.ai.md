+++
title = "GetOverlandDifficultyDisabledReason"
api_version = "101051"
category = "General"
+++

# GetOverlandDifficultyDisabledReason

Returns the reason why overland difficulty is disabled.

## Signature

```lua
GetOverlandDifficultyDisabledReason()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| disabledReason | OverlandDifficultyDisabledReason | The reason why overland difficulty is disabled. |

## Example

```lua
local disabledReason = GetOverlandDifficultyDisabledReason()
if disabledReason ~= OVERLAND_DIFFICULTY_DISABLED_REASON_NONE then
    -- Difficulty is disabled
end
