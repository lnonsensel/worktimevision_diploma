import React from 'react';
import * as d3 from 'd3';
import './ActivityChart.css';

const ActivityChart = ({ data }) => {
  const chartRef = React.useRef();
  const width = 600;
  const height = 300;
  const margin = { top: 20, right: 30, bottom: 40, left: 40 };

  React.useEffect(() => {
    if (!data || data.length === 0) return;

    const svg = d3.select(chartRef.current);
    svg.selectAll("*").remove();

    const chartSvg = svg
      .append("g")
      .attr("transform", `translate(${margin.left},${margin.top})`);

    const xScale = d3.scaleBand()
      .domain(data.map(d => d.state))
      .range([0, width - margin.left - margin.right])
      .padding(0.1);

    const yScale = d3.scaleLinear()
      .domain([0, d3.max(data, d => d.duration)])
      .range([height - margin.top - margin.bottom, 0]);

    // Ось X
    chartSvg.append("g")
      .attr("transform", `translate(0,${height - margin.top - margin.bottom})`)
      .call(d3.axisBottom(xScale));

    // Ось Y
    chartSvg.append("g")
      .call(d3.axisLeft(yScale));

    // Колонки
    chartSvg.selectAll(".bar")
      .data(data)
      .enter()
      .append("rect")
      .attr("class", "bar")
      .attr("x", d => xScale(d.state))
      .attr("y", d => yScale(d.duration))
      .attr("width", xScale.bandwidth())
      .attr("height", d => height - margin.top - margin.bottom - yScale(d.duration))
      .attr("fill", d => {
        switch(d.state) {
          case 'working': return '#3498db';
          case 'meeting': return '#2ecc71';
          case 'break': return '#f39c12';
          default: return '#9b59b6';
        }
      });

    // Подписи
    chartSvg.selectAll(".label")
      .data(data)
      .enter()
      .append("text")
      .attr("class", "label")
      .attr("x", d => xScale(d.state) + xScale.bandwidth() / 2)
      .attr("y", d => yScale(d.duration) - 5)
      .attr("text-anchor", "middle")
      .text(d => `${d.duration} мин`);

  }, [data]);

  return (
    <div className="activity-chart">
      <h3>Распределение времени по активностям</h3>
      <svg ref={chartRef} width={width} height={height}></svg>
    </div>
  );
};

export default ActivityChart;