+++
title = "GetItemLinkNumContainerSetIds"
api_version = "101051"
category = "General"
+++

# GetItemLinkNumContainerSetIds

Returns the number of container set IDs associated with the specified item link.

## Signature

```lua
GetItemLinkNumContainerSetIds(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numSetIds | integer | The number of container sets found in the item link. |

## Example

```lua
local itemLink = "someItemLink"
local numContainerSets = GetItemLinkNumContainerSetIds(itemLink)
