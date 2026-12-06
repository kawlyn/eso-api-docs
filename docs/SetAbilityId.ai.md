+++
title = "SetAbilityId"
api_version = "101051"
category = "General"
+++

# SetAbilityId

Sets the ability ID for a tooltip control to display the correct ability information.

## Signature

```lua
SetAbilityId(*integer* _abilityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability to display in the tooltip. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local abilityId = 12345
AbilityTooltip:SetAbilityId(abilityId)
