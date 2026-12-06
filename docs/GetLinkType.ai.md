+++
title = "GetLinkType"
api_version = "101051"
category = "General"
+++

# GetLinkType

Returns the type of a provided item link.

## Signature

```lua
GetLinkType(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link string to analyze. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| linkType | [LinkType|#LinkType] | The type of the provided link. |

## Example

```lua
local linkType = GetLinkType(link)
