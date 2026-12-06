+++
title = "GetAutoMapNavigationCommonZoomOutMapIndex"
api_version = "101051"
category = "General"
+++

# GetAutoMapNavigationCommonZoomOutMapIndex

Returns the map index used for the common zoom-out state in auto-navigation.

## Signature

```lua
GetAutoMapNavigationCommonZoomOutMapIndex()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| commonMapIndex | luaindex:nilable | The map index for the common zoom-out state in auto-navigation. |

## Example

```lua
local mapIndex = GetAutoMapNavigationCommonZoomOutMapIndex()
if mapIndex then
    -- Logic follows
end
