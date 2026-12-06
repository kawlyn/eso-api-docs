+++
title = "DoesGroupFinderSearchListingRequireVOIP"
api_version = "101051"
category = "Group & Instance"
+++

# DoesGroupFinderSearchListingRequireVOIP

Determines whether a specific group finder search listing requires Voice Over IP (VOIP) communication.

## Signature

```lua
DoesGroupFinderSearchListingRequireVOIP(*luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the group finder search listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| requiresVOIP | bool | True if the listing requires VOIP, false otherwise. |

## Example

```lua
local index = 1
local requiresVOIP = DoesGroupFinderSearchListingRequireVOIP(index)
