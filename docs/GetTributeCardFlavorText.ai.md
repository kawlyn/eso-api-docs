+++
title = "GetTributeCardFlavorText"
api_version = "101051"
category = "General"
+++

# GetTributeCardFlavorText

Retrieves the flavor text associated with a specific tribute card definition ID.

## Signature

```lua
GetTributeCardFlavorText(*integer* _cardDefId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| cardDefId | integer | The definition ID of the tribute card. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| flavorText | string | The flavor text string for the card. |

## Example

```lua
local flavorText = GetTributeCardFlavorText(cardDefId)
