+++
title = "GetItemSetInfo"
api_version = "101051"
category = "General"
+++

# GetItemSetInfo

Retrieves information about an item set, including its name, bonus count, and equipped status.

## Signature

```lua
GetItemSetInfo(*integer* _itemSetId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemSetId | integer | The unique identifier of the item set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasSet | bool | Indicates if the item set exists. |
| setName | string | The name of the item set. |
| numBonuses | integer | The number of set bonuses. |
| numNormalEquipped | integer | The number of normal items equipped. |
| numPerfectedEquipped | integer | The number of perfected items equipped. |
| maxEquipped | integer | The maximum number of items that can be equipped. |

## Example

```lua
local hasSet, setName, numBonuses = GetItemSetInfo(12345)
if hasSet then
    print("Set Name: " .. setName)
end
