+++
title = "IsInJusticeEnabledZone"
api_version = "101051"
category = "General"
+++

# IsInJusticeEnabledZone

Checks whether the player is currently in a zone where the Justice system is enabled.

## Signature

```lua
IsInJusticeEnabledZone()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isInJusticeZone | bool | True if the player is in a zone where the Justice system is enabled; otherwise false. |

## Example

```lua
if IsInJusticeEnabledZone() then
    OnInfamyUpdated()
else
    self.control:SetHidden(true)
    self.control:SetAlpha(0)
end
