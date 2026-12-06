+++
title = "HasActiveCompanion"
api_version = "101051"
category = "General"
+++

# HasActiveCompanion

Checks if the player currently has an active companion and returns a boolean value indicating the result.

## Signature

```lua
HasActiveCompanion()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasActiveCompanion | bool | True if the player has an active companion; otherwise, false. |

## Example

```lua
if HasActiveCompanion() then
    self.companionIcon:SetTexture(ZO_COMPANION_MANAGER:GetActiveCompanionIcon())
    self:RefreshCompanionLevel(true)
end
