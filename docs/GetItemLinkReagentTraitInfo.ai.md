+++
title = "GetItemLinkReagentTraitInfo"
api_version = "101051"
category = "General"
+++

# GetItemLinkReagentTraitInfo

Retrieves information about a reagent trait from an item link.

## Signature

```lua
GetItemLinkReagentTraitInfo(string itemLink, luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to inspect. |
| index | luaindex | The index of the trait to retrieve information for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| known | bool:nilable | Whether the trait is known by the player. |
| name | string:nilable | The name of the trait. |

## Example

```lua
local known, name = GetItemLinkReagentTraitInfo(itemLink, 1)
if known ~= nil then
    print("Trait known: " .. tostring(known) .. ", Name: " .. name)
end
