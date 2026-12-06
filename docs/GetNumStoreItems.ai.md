+++
title = "GetNumStoreItems"
api_version = "101051"
category = "General"
+++

# GetNumStoreItems

Returns the number of items currently available in the store.

## Signature

```lua
GetNumStoreItems()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numItems | integer | The number of items in the store. |

## Example

```lua
local numItems = GetNumStoreItems()
for entryIndex = 1, numItems do
    local icon, name, stack, price, sellPrice, meetsRequirementsToBuy, meetsRequirementsToEquip, displayQuality, questNameColor, currencyType1, currencyQuantity1,
        currencyType2, currencyQuantity2, entryType, buyStoreFailure, buyErrorStringId, actorCategory = GetStoreEntryInfo(entryIndex)
end
