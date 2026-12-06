+++
title = "GetStoreEntryInfo"
api_version = "101051"
category = "General"
+++

# GetStoreEntryInfo

Retrieves detailed information about a specific item entry in the store, including pricing, requirements, and currency details.

## Signature

```lua
GetStoreEntryInfo(*luaindex* _entryIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| entryIndex | luaindex | The index of the store entry. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | textureName | The icon texture of the item. |
| name | string | The name of the item. |
| stack | integer | The stack size of the item. |
| price | integer | The price of the item. |
| sellPrice | integer | The sell price of the item. |
| meetsRequirementsToBuy | bool | True if the player meets the requirements to buy the item. |
| meetsRequirementsToUse | bool | True if the player meets the requirements to use the item. |
| quality | integer | The quality of the item. |
| questNameColor | bool | Indicates if the name should be colored for quest items. |
| currencyType1 | [CurrencyType|#CurrencyType] | The type of currency used for the first price. |
| currencyQuantity1 | integer | The quantity of the first currency. |
| currencyType2 | [CurrencyType|#CurrencyType] | The type of currency used for the second price. |
| currencyQuantity2 | integer | The quantity of the second currency. |
| entryType | [StoreEntryType|#StoreEntryType] | The type of the store entry. |
| buyStoreFailure | [StoreFailure|#StoreFailure] | The failure reason if the player cannot buy the item. |
| buyErrorStringId | integer | The string ID for the buy error message. |
| actorCategory | integer | The category of the actor associated with the item. |

## Example

```lua
local icon, name, stack, price, sellPrice, meetsRequirementsToBuy, meetsRequirementsToUse, quality, questNameColor, currencyType1, currencyQuantity1, currencyType2, currencyQuantity2, entryType, buyStoreFailure, buyErrorStringId, actorCategory = GetStoreEntryInfo(entryIndex)
