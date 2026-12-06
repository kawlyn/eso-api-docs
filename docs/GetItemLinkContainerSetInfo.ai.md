+++
title = "GetItemLinkContainerSetInfo"
api_version = "101051"
category = "General"
+++

# GetItemLinkContainerSetInfo

Retrieves information about a specific container set associated with an item link.

## Signature

```lua
GetItemLinkContainerSetInfo(string itemLink, luaindex containerSetIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to inspect. |
| containerSetIndex | luaindex | The index of the container set to retrieve information for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasSet | bool | Whether the item belongs to a container set. |
| setName | string | The name of the container set. |
| numBonuses | integer | The number of bonuses provided by the set. |
| numNormalEquipped | integer | The number of normal items from the set currently equipped. |
| maxEquipped | integer | The maximum number of items from the set that can be equipped. |
| setId | integer | The ID of the container set. |
| numPerfectedEquipped | integer | The number of perfected items from the set currently equipped. |

## Example

```lua
local itemLink = "someItemLinkString"
local numContainerSets = GetItemLinkNumContainerSetIds(itemLink)
for setIndex = 1, numContainerSets do
    local hasSet, setName, numBonuses, numNormalEquipped, maxEquipped, setId, numPerfectedEquipped = GetItemLinkContainerSetInfo(itemLink, setIndex)
    if hasSet then
        -- Handle set info
    end
end
