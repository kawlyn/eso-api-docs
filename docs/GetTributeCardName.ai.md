+++
title = "GetTributeCardName"
api_version = "101051"
category = "General"
+++

# GetTributeCardName

Returns the localized name of a tribute card definition given its ID.

## Signature

```lua
GetTributeCardName(*integer* _cardDefId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| cardDefId | integer | The ID of the tribute card definition. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The localized name of the tribute card definition. |

## Example

```lua
local cardName = GetTributeCardName(cardId)
