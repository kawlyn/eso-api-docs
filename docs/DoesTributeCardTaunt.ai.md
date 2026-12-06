+++
title = "DoesTributeCardTaunt"
api_version = "101051"
category = "General"
+++

# DoesTributeCardTaunt

Checks if a tribute card definition has a taunt effect.

## Signature

```lua
DoesTributeCardTaunt(cardDefId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| cardDefId | integer | The tribute card definition ID to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| taunts | bool | True if the card has a taunt effect, false otherwise. |

## Example

```lua
local cardDefId = 12345
if DoesTributeCardTaunt(cardDefId) then
    print("Card has taunt")
end
