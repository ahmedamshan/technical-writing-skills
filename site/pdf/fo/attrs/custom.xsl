<?xml version="1.0" encoding="UTF-8"?>
<!-- PDF styles that replace the DITA-OT defaults. -->
<xsl:stylesheet version="3.0"
  xmlns:xsl="http://www.w3.org/1999/XSL/Transform"
  xmlns:fo="http://www.w3.org/1999/XSL/Format">

  <xsl:variable name="accent" select="'#1b6355'"/>

  <!-- Body text in the same sans-serif font as the headings, aligned with them. -->
  <xsl:attribute-set name="__fo__root">
    <xsl:attribute name="font-family">sans-serif</xsl:attribute>
  </xsl:attribute-set>
  <xsl:variable name="side-col-width">0pt</xsl:variable>

  <xsl:attribute-set name="topic.title">
    <xsl:attribute name="color" select="$accent"/>
    <xsl:attribute name="border-after-width">1pt</xsl:attribute>
    <xsl:attribute name="border-after-color" select="$accent"/>
  </xsl:attribute-set>
  <xsl:attribute-set name="topic.topic.title">
    <xsl:attribute name="color" select="$accent"/>
    <xsl:attribute name="border-after-width">0.5pt</xsl:attribute>
    <xsl:attribute name="border-after-color" select="$accent"/>
  </xsl:attribute-set>

  <!-- Open questions for the reviewer. -->
  <xsl:attribute-set name="draft-comment">
    <xsl:attribute name="background-color">#fff6df</xsl:attribute>
    <xsl:attribute name="color">#1c2523</xsl:attribute>
    <xsl:attribute name="border">0.75pt solid #a86f00</xsl:attribute>
    <xsl:attribute name="padding">5pt</xsl:attribute>
    <xsl:attribute name="margin-left">6pt</xsl:attribute>
    <xsl:attribute name="margin-right">6pt</xsl:attribute>
    <xsl:attribute name="space-before">8pt</xsl:attribute>
    <xsl:attribute name="space-after">8pt</xsl:attribute>
  </xsl:attribute-set>
</xsl:stylesheet>
