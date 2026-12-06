+++
title = "GetItemLinkRequiredChampionPoints"
api_version = "101051"
category = "General"
+++

# GetItemLinkRequiredChampionPoints

Returns the number of champion points required to use the specified item link.

## Signature

```lua
GetItemLinkRequiredChampionPoints(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| requiredChampionPoints | integer | The required champion points. |

## Example

```lua
local itemLink = "someItemLinkString"
local requiredChampionPoints = GetItemLinkRequiredChampionPoints(itemLink)
if requiredChampionPoints > 0 then
    print("Item requires " .. requiredChampionPoints .. " champion points.")
end
