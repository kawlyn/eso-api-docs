+++
title = "MarkEULAAsViewed"
api_version = "101051"
category = "General"
+++

# MarkEULAAsViewed

Marks a specific type of End User License Agreement (EULA) as viewed.

## Signature

```lua
MarkEULAAsViewed(eulaType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| eulaType | EULAType | The type of EULA to mark as viewed. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
MarkEULAAsViewed(EULA_TYPE_ADDON_EULA)
