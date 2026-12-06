+++
title = "DoesGroupFinderFilterRequireVOIP"
api_version = "101051"
category = "Group & Instance"
+++

# DoesGroupFinderFilterRequireVOIP

Checks whether the Group Finder filter requires Voice Over IP (VOIP) communication.

## Signature

```lua
DoesGroupFinderFilterRequireVOIP()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| setState | bool | Returns `true` if the filter requires VOIP, otherwise returns `false`. |

## Example

```lua
local requiresVOIP = DoesGroupFinderFilterRequireVOIP()
