import React, { useEffect, useRef } from 'react';
import * as d3 from 'd3';
import './Heatmap.css';

const Heatmap = ({ data, width = 800, height = 400 }) => {
  const ref = useRef();

  useEffect(() => {
    if (!data || data.length === 0) return;

    const svg = d3.select(ref.current);
    svg.selectAll("*").remove();

    // Создание шкалы цветов
    const colorScale = d3.scaleSequential()
      .interpolator(d3.interpolateYlGnBu)
      .domain([0, d3.max(data, d => d.duration)]);

    // Отрисовка тепловой карты
    svg.selectAll("rect")
      .data(data)
      .enter()
      .append("rect")
      .attr("x", d => d.x)
      .attr("y", d => d.y)
      .attr("width", 50)
      .attr("height", 50)
      .attr("fill", d => colorScale(d.duration))
      .attr("stroke", "#fff")
      .attr("stroke-width", 1)
      .append("title")
      .text(d => `${d.activity}: ${d.duration} мин`);

  }, [data, width, height]);

  return (
    <div className="heatmap-container">
      <h3>Тепловая карта активности</h3>
      <svg ref={ref} width={width} height={height}></svg>
      <div className="heatmap-legend">
        <span>Низкая активность</span>
        <div className="gradient-bar"></div>
        <span>Высокая активность</span>
      </div>
    </div>
  );
};

export default Heatmap;