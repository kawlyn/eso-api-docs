+++
title = "GetCollectibleLink"
api_version = "101051"
category = "Collectibles"
+++

# GetCollectibleLink

Returns a link string for a collectible based on the specified link style.

## Signature

```lua
GetCollectibleLink(*integer* _collectibleId_, *[LinkStyle|#LinkStyle]* _linkStyle_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |
| linkStyle | [LinkStyle|#LinkStyle] | The style of the link to generate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The link string for the collectible. |

## Example

```lua
local link = GetCollectibleLink(collectibleId, LINK_STYLE_BRACKETS)
