+++
title = "GetNumDeathRecapHints"
api_version = "101051"
category = "General"
+++

# GetNumDeathRecapHints

Returns the number of death recap hints available.

## Signature

```lua
GetNumDeathRecapHints()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numHints | integer | The number of death recap hints available. |

## Example

```lua
local numHints = GetNumDeathRecapHints()

if numHints == 0 then
    self:AddHint(GetString(SI_DEATH_RECAP_NO_HINTS))
else
    -- Handle hints
end
