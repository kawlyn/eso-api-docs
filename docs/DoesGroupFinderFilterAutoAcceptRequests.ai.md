+++
title = "DoesGroupFinderFilterAutoAcceptRequests"
api_version = "101051"
category = "Group & Instance"
+++

# DoesGroupFinderFilterAutoAcceptRequests

Returns a boolean value indicating whether the auto-accept requests filter is currently enabled in the Group Finder.

## Signature

```lua
DoesGroupFinderFilterAutoAcceptRequests()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| setState | bool | Returns true if the auto-accept requests filter is enabled, otherwise returns false. |

## Example

```lua
local isEnabled = DoesGroupFinderFilterAutoAcceptRequests()
