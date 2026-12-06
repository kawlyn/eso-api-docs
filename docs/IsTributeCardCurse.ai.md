+++
title = "IsTributeCardCurse"
api_version = "101051"
category = "General"
+++

# IsTributeCardCurse

Checks if a tribute card is a curse card.

## Signature

```lua
IsTributeCardCurse(cardDefId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| cardDefId | integer | The definition ID of the tribute card. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isCurse | bool | True if the card is a curse card, otherwise false. |

## Example

```lua
local cardDefId = 12345
if IsTributeCardCurse(cardDefId) then
    print("This is a curse card.")
end
