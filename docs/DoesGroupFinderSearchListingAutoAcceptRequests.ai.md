+++
title = "DoesGroupFinderSearchListingAutoAcceptRequests"
api_version = "101051"
category = "Group & Instance"
+++

# DoesGroupFinderSearchListingAutoAcceptRequests

Checks whether a specific Group Finder search listing automatically accepts requests.

## Signature

```lua
DoesGroupFinderSearchListingAutoAcceptRequests(*luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the Group Finder search listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| autoAcceptsRequests | bool | True if the listing automatically accepts requests, false otherwise. |

## Example

```lua
local autoAccept = DoesGroupFinderSearchListingAutoAcceptRequests(1)
