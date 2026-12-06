+++
title = "GetGroupFinderSearchListingDescriptionByIndex"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderSearchListingDescriptionByIndex

Retrieves the description text for a specific group finder search listing index.

## Signature

```lua
GetGroupFinderSearchListingDescriptionByIndex(*luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the group finder search listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| description | string | The description text of the group finder search listing. |

## Example

```lua
local description = GetGroupFinderSearchListingDescriptionByIndex(1)
